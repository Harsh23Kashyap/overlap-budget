# Overlap Budget — an isolated risk-budget audit

Pinnedsource: Avery, da Silva, Jensen, Safe Bayesian Optimization with Counterfactual Policies, arXiv2607.05620v2. Reimplements only Eq26risk adjustment, paired with Eq25sum of component error budgets. Does not run fullSafeOpt-CPC, demonstrate weighted exchangeability, or falsifythefulltheorem.

Prospectivelyfixed48authoredbudgetcells(α4values×per-componentε4values×m3values);44feasible/4negative-budgetcells retained withoutscoringlaws.12zeroεcontrolcells. Allquantitiesrational, no models or original benchmark datasets.

Across44feasiblecells:
- Eq26:552distinctwithin-cell/rulejointlaws,100aboveα,30cellsadmitanabove-targetlaw. Maxexcess3/68≈4.412percentagepoints.0independencecontrolbreaches.
- Ordinaryunioncontrol:553laws,0aboveα.
- Unadjustedcontrol:588laws,544aboveα;32independencecontrolbreaches.

These counts are a finite authored census, not real-world frequencies. Total1693jointlaws; separatechecker reconstructs9900entries in2×(m+1)atomtables,checkscomponentmarginals/allbudgets/risks/conditionals,endpoints/independencecontrols;4plantedcorruptions rejected. Same-environment bounded rerun byteidentical. Firststudy/check succeeded.

Defaultcell20: α1/10,twocomponents eachε1/50,e1/25. Eq26alloweda1/16. WithdisjointA/B,c0,union41/400=.1025exceeds.1by1/400(.25pp). Atomicprobabilities[359/400,1/16,1/25,0]. Atindependencec1/400,union1/10exactly. Unioncontrola3/50,worstunion1/10.

ForabstracteventsA/B, P(AorB)=a+(1−a)P(B|notA). ConditionalP(B|notA)≤e sufficesforproductbudget;independenceissufficientbutnotnecessary. MarginalP(B)≤edoesnotsupplythatconditionalbound. We defineworst-compatibletrueeventV=AorB for this isolated audit. This does not establishthatfulloptimizer/conformalcalibrationrealizes these laws or has an actualviolationrateaboveα. Componentfailuresmutuallyexclusiveforunionboundtightness; differentfromA/Bindependence. Unionbound/dependencearithmeticstandard,notnoveltheory.

A deterministic sign illustrationcan realizeV=AorB inq-stylearithmetic: U=0,ω=0,Y=−1onAand0otherwise,Ysoc=1onBand0otherwise. SurrogateY−U<0iffA; trueY−Ysoc<0iffAorB. This illustrateseventdecompositiononly; it doesnotconstructthepaper'scalibrationset,weightedexchangeability,orSafeOptactions.

RawstudySHA25698bd58b545f6d4fab5663954bbbd5fe44cdf435d4fd3be2f4f7105ff645bfeb3. SourcePDFSHA735eaba2b870b0c1dc001788d257ef73db5e5979b741ba82330c73808d8b6130. DirectPDF/HTML agreeontheoremmarginalwording; initialsearchrenderingwithfinite-horizon/binomialwordingnotused. FirstUIaria-labelgroupincompletefixed;openingfinding/copyimproved. ManualQAgapsinQUALITY.md.
