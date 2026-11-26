#!/usr/bin/env python
"""Diagnostik eff-dim GPT-2 v2 — diperbaiki: teks-panjang + pisah anisotropi vs rank-fungsional."""
import json, numpy as np, torch
from transformers import GPT2Model, GPT2TokenizerFast
torch.set_num_threads(4)
MODEL="gpt2"
tok=GPT2TokenizerFast.from_pretrained(MODEL)
model=GPT2Model.from_pretrained(MODEL, attn_implementation="eager").eval()

# teks-panjang & beragam (>256 token) — kondisi-nyata, cukup token agar eff-dim tak-dibatasi-T
LONG=("General relativity describes gravitation as the curvature of a four dimensional spacetime manifold, "
"where the presence of mass and energy determines how geodesics bend and how clocks run at different rates. "
"Quantum mechanics, by contrast, governs the microscopic world through probability amplitudes, superposition, "
"and entanglement, where measurement collapses a wavefunction into a definite outcome. Reconciling these two "
"pillars remains the central unsolved problem of theoretical physics. Information theory provides a bridge: "
"entropy measures uncertainty, mutual information measures shared structure, and channel capacity bounds "
"communication. In machine learning, deep neural networks transform representations layer by layer, and the "
"effective dimension of those representations can collapse when many directions become redundant. Graph neural "
"networks suffer over smoothing, transformers exhibit rank collapse, and self supervised methods face "
"dimensional collapse. Ecologists study how species diversity responds to habitat fragmentation and climate "
"variability across continents. Historians debate the causes of the industrial revolution and its uneven "
"spread through societies. A chef balances acidity, salt, fat, and heat to compose a memorable dish, while a "
"musician arranges harmony, rhythm, and timbre into a coherent phrase. The stock market reacts to interest "
"rates, corporate earnings, geopolitical tension, and the collective mood of countless participants trading "
"in real time. Rivers carve canyons over millions of years, depositing sediment that records ancient climates "
"in layered stone. The immune system distinguishes self from foreign invaders through an elaborate molecular "
"choreography of receptors and signaling cascades that adapt over a lifetime of exposure to pathogens.")

ids=tok(LONG,return_tensors="pt",truncation=True,max_length=512)
T=ids["input_ids"].shape[1]
with torch.no_grad():
    out=model(**ids,output_hidden_states=True,output_attentions=True)

def spec(M):
    Mc=M-M.mean(0,keepdims=True)
    s=np.linalg.svd(Mc,compute_uv=False); return s
def effdim(s):
    p=s**2; tot=p.sum()
    if tot<=0: return 1.0
    p=p/tot; p=p[p>1e-12]; return float(np.exp(-(p*np.log(p)).sum()))
def effdim_drop_top(M,k=1):
    # buang k arah-dominan (anisotropi/rogue-dims) → rank-fungsional
    Mc=M-M.mean(0,keepdims=True)
    U,S,Vt=np.linalg.svd(Mc,full_matrices=False)
    S2=S.copy(); S2[:k]=0.0
    return effdim(S2)

hs=[h[0].numpy() for h in out.hidden_states]
ed_hidden=[effdim(spec(h)) for h in hs]
ed_hidden_dtop=[effdim_drop_top(h,1) for h in hs]

# counterfactual attn-only (tanpa residual/MLP)
X=hs[0].copy(); ed_attn=[effdim(spec(X))]
for L in range(len(out.attentions)):
    P=out.attentions[L][0].mean(0).numpy(); X=P@X; ed_attn.append(effdim(spec(X)))

res={"model":MODEL,"T":int(T),"d":768,"n_layers":12,
     "effdim_hidden":ed_hidden,"effdim_hidden_drop_top1":ed_hidden_dtop,"effdim_attn_only":ed_attn,
     "verdict":{"hidden_final":ed_hidden[-1],"hidden_min":min(ed_hidden),
                "hidden_dtop_final":ed_hidden_dtop[-1],"hidden_dtop_min":min(ed_hidden_dtop),
                "attn_only_final":ed_attn[-1],"attn_only_min":min(ed_attn),
                "residual_holds_vs_attn": bool(min(ed_hidden_dtop[1:]) > 2*min(ed_attn[1:]))}}
json.dump(res,open("/home/claude/tifpy_work/handoff/gpt2_diag_v2.json","w"),indent=1)
print("DONE_DIAG T=%d"%T)
print("hidden raw:     ",[round(x,1) for x in ed_hidden])
print("hidden drop-top1:",[round(x,1) for x in ed_hidden_dtop])
print("attn-only:      ",[round(x,1) for x in ed_attn])
print("verdict:",json.dumps(res["verdict"]))
