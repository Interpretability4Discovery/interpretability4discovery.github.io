# Interpretability for Discovery

## NeurIPS 2026 accepted-paper report

The workshop roster lists 80 papers. All 80 PDFs were retrieved and verified on 3 December 2026. OpenReview’s Accept-tab query returned 77 records. The other three were indexed under a generic submission label, and each had an explicit Accept decision. [Workshop roster](https://interpretability4discovery.github.io/papers.html) · [OpenReview Accept tab](https://openreview.net/group?id=NeurIPS.cc/2026/Workshop/Interp4Discovery#tab-accept)

The three roster-only entries are “Closed-Form of the Local Galactic Potential and Stellar Distribution Function from Gaia DR3,” “When Does Interpretability Support Discovery? Identification-Aware Audits of Model Internals,” and “Sparse Autoencoder Features Causally Influence Active-Site Token Predictions.”

The paper notes summarize author-reported evidence from workshop abstracts and selected paper text. The themes assign one primary category per paper by its dominant question or application. Counts describe this editorial grouping. Papers often span several themes.

## Themes and trends

### From readout to mechanism

A probe establishes that a readout can recover information from an activation. The card-counting study shows the gap between recovering information and demonstrating that the decision uses it. The CT study adds a further distinction between what is decodable, what a targeted intervention can make the report say, and what the image supports. The AION-1 spotlight gives a complementary positive example: a targeted ablation localizes a contribution, while identifying the computation still requires stronger tests.

### Search and measurement can create apparent mechanisms

The strongest recurring caution concerns selection. If the proposed direction is chosen after testing many alternatives, a fair null must reproduce that search. A similar issue occurs when sparsity changes the variance of an alignment statistic or when the apparent performance of two steering methods depends on whose concepts enter the test. Target-token composition and residual stimulus cues are other examples of how a measurement can favor a particular explanation. These are cross-paper patterns visible in this program, without a year-over-year comparison.

### Known answers calibrate interpretability

Solved games, known guidance laws, finite-difference operators, and feasible chip-placement repairs give the investigator an independent target. The guidance paper’s local agreement with Q-law and the PDE paper’s weaker match at higher modes illustrate why recovered equations or algorithms should be tied to their evaluation regimes. Board-game calibration also exposes an evaluation choice: practical shortfall from picking a dictionary can be small even when dictionary ranks disagree.

### External validity is a distinct experiment

The fMRI study tests a compact predictor on held-out participants and turns it into a candidate for further neuroscience work. The ECG work shows how a strong comparison against prior measurements can shrink an apparent discovery, even when an atrial dependency replicates. Astronomy provides another useful test: models can organize objects similarly while failing to transfer a physical readout. Each example separates evidence about the sampled model and dataset from evidence for a scientific claim that generalizes.

### The workshop uses models in two ways

Some papers treat the trained model as the subject, asking which internal computations support a behavior. Others use the model as an instrument to nominate a physical or biological hypothesis. The two spotlight entries illustrate this breadth: AION-1 is a concentrated model case study, while Mechanist studies automation of interpretability experiments. The comparison cuts across the domains in the roster and helps explain why a strong model-level result may still leave a domain-level question open.

## Findings to read closely

### A model can have a localized mechanism whose computation remains unknown

The AION-1 study located most of a multimodal redshift advantage in block one, with a large contribution from one attention head. Keeping the head while suppressing its peers preserved nearly all of the advantage in the tested block. The authors’ astrophysically motivated candidate computations did not explain it. This is direct evidence about where AION-1 obtains an advantage, paired with an unresolved question about what it computes. [Workshop paper](https://openreview.net/forum?id=Zk2lVgRPom)

### Causal importance can come from the model’s mesh

Ablating a mesh-locked GraphCast feature worsened geopotential-height prediction. The result shows why an audit restricted to features with recognizable meteorological labels can miss forecasting dependencies. Cyclone interventions establish sensitivity of modeled trajectories under the studied conditions, with separate questions about physical explanation and generalization across storms. [Workshop paper](https://openreview.net/forum?id=yqkyXi9A3H)

### A large model nominated a compact, held-out fMRI hypothesis

Two analyses converged on temporal autocorrelation in a brain network. Three prespecified features reached a correlation of 0.218 on 280 held-out people, versus 0.222 for the 512-dimensional model. The similar estimates motivate independent replication and a stronger test of the nominated physiological interpretation. [Workshop paper](https://openreview.net/forum?id=0KplE7FkqO)

### Shared geometry can coexist with failed physical transfer

The astronomy study found aligned final representations among the compared survey models even though transferred redshift probes had negative R². The result shows that a structural metric and a task-specific physical readout can give different answers about transfer. [Workshop paper](https://openreview.net/forum?id=Xw72C0uPBw)

### A comparison can look layer-specific because of which tokens it scores

Changing the composition of the predicted targets altered the depth-specialization result. The broader conclusion weakened under target-type controls, while a narrower content-token effect survived under a separate intervention and horizon. [Workshop paper](https://openreview.net/forum?id=mOjzm8ppWG)

### A known answer makes a negative result interpretable

The committed solved-game comparison found no discovery beyond the known heuristic. A longer exploratory search found evidence for additional directions. Reporting the exploratory run separately makes it possible to distinguish the original test from evidence generated after changing search effort. [Workshop paper](https://openreview.net/forum?id=hYTOud7Syk)

## Paper-by-paper overview

### Evidence and failure modes (14)

Experiments interrogate the controls, reference laws, or assumptions needed to interpret a discovery claim.

**Agreement-Tested Coordinates: When Named Features Can Support Discovery, and When They Cannot**

Tong Wang, Yiqing Xu, Leo Yang Yang

Independent raters agreed more on the proposed feature definitions than on baseline concepts (median κ 0.70 versus 0.11). Rare or compositional concepts remained difficult to certify. [Source](https://openreview.net/forum?id=isopc8qqsu)

**Before the Critic: Outcome-Free Audit of Finite Reference Laws for Interpretability-Based Discovery**

Minji Kim, Weiman Yuan, Sunho Park, Xin Maizie Zhou, Tae Hyun Hwang

All 30 tested reference-law settings failed the prespecified context gates. The authors stopped before testing the biological outcome, leaving the underlying hypothesis open. [Source](https://openreview.net/forum?id=K41VM1RpQQ)

**Sparsity, Not Alignment: How a Standard Interpretability Test Manufactures Discovery in a Genomic Foundation Model**

Youssef Naciri Zerta

A genomic-model alignment test selected high-variance sparse features even when score location barely differed from nulls. Dictionary size amplified the apparent discovery signal. [Source](https://openreview.net/forum?id=ylq4DuLQjX)

**Unexplained Variance Is Not Evidence of Discovery: Validating Interpretability-Derived Claims in ECG Age Models**

Tejas Karusala, San hashim

More exhaustive baselines changed how much ECG-age variation looked novel. A replicated atrial dependence survived, but much of the age gap remained unexplained. [Source](https://openreview.net/forum?id=8YkIwyNYLv)

**When Audio Residuals Are Still Visible: A Failure Mode for Interpretability-Driven Discovery in fMRI**

Andy Zhang, Jaden Chun

A stimulus-only control predicted the residualized fMRI endpoint above chance. This establishes a competing explanation for the evaluation result. [Source](https://openreview.net/forum?id=TCsHpblXiu)

**When Does Interpretability Support Discovery? Identification-Aware Audits of Model Internals**

Joseph Hidirligil

Shortcut-trained models scored highly on ordinary predictions and probes, but failed matched counterfactual and patching tests in arithmetic and graph reachability. The audit ties each claim to the test that can support it. [Workshop roster](https://interpretability4discovery.github.io/papers.html)

**When Predictive Weights Look Causal: An Audit Protocol for Interpretability-Based Discovery**

Ankit Hemant Lade, Sai Krishna Jasti, Aman Chadha, Indar Kumar

The apparent causal benefit of a predictive bottleneck vanished at larger sample size and depended on a comparator returning zero scores. The audit is scoped to the tested score family. [Source](https://openreview.net/forum?id=mSEUHSjiwA)

**Your Intervention Was Too Narrow: Mechanism Width as a Precondition for Interpretability-Driven Discovery**

Sumit Yadav, Basanta Joshi

For some model effects, multi-unit interventions succeeded where single-unit tests failed. Representation recovery and behavioral recovery could occur at different widths. [Source](https://openreview.net/forum?id=aDQHyo9kyh)

**Position: Mechanistic Interpretability Needs a Logic of Inference**

Zhimin Hu, Chen Jiang, Hanbo Xie, Apurva Ratan Murty, Sashank Varma

The position paper proposes an inference logic for testing mechanisms and connecting them to hypotheses about external systems. [Source](https://openreview.net/forum?id=8Duo4yczA6)

**Gate-Based Feature Importance in Simulation-Based Inference for EEG: A Cautionary Tale**

Shrivatsa Deshmukh, Sasha Brenner, Nico Scherf, Thomas R. Knösche

A learned gate down-weighted total power even though independent tests found it highly informative. Predictive accuracy remained nearly unchanged by gating. [Source](https://openreview.net/forum?id=Pf2R4B079J)

**One Concept Per Activation: Introspection Methods Fail To Verbalize All Concepts Within Superimposed Activations**

Jayden Ramirez

When activations combined multiple concepts, introspection descriptions often reflected the dominant one. Missing verbalization provided weak evidence for absence in the activation. [Source](https://openreview.net/forum?id=RMS2IfAEiO)

**Structure Is Not Mechanism: Auditing Shortcut Features in Medical Vision Models**

Pranav Singla, Sachin Prasanth, Xinge Guo, Xingjian Li, Min Xu

Recurring medical-vision structures supported differing functional interpretations across datasets and architectures. Independent evidence mattered for distinguishing shortcut use from pathology-related behavior. [Source](https://openreview.net/forum?id=FnfXRgnAk9)

**Target-Token Asymmetry Can Masquerade as Depth Specialization**

Danlin Li, Miao Li, Xu Han, Jiecheng Lu

Differences in token composition mimicked depth specialization. Controlling target type weakened the broader interpretation while leaving a narrower effect. [Source](https://openreview.net/forum?id=mOjzm8ppWG)

**The Intervention Lottery: Search-Matched Nulls for Reliable Discovery from Protein-Model Steering**

Ishaan Gangwani, Jenissa Jain, Aayam Bansal, Pranay Sadani

A promising protein-model interpretation lost support when evaluated against selection-matched controls. The study highlights the impact of search on the evidentiary value of an intervention. [Source](https://openreview.net/forum?id=sIUZNFXIUn)

### Representations and interpretability tools (11)

These papers propose or evaluate tools for extracting, naming, organizing, and testing learned concepts.

**Mechanist: AI as a Scientific Instrument for Discovering the Mechanisms of Intelligence**

Mengru Wang, Shuofei Qiao, Zhenqian Xu, Haoming Xu, Haoxiong Wang, Xin Xu, Yunzhi Yao, Ningyu Zhang

Mechanist automates parts of hypothesis generation and experimental analysis. Its language-model case studies examine how belief-related representations emerge and how they relate to behavior. [Source](https://openreview.net/forum?id=n84c5B6Cud)

**Autonomous Field Guides: Sparse Autoencoders and Heuristic Ranking for Diagnostic Trait Learning**

Jacob Beattie, Samuel Stevens, Tanya Berger-Wolf

Top-ranked vision features matched known diagnostic traits in three mimic pairs. Feature splitting and one unconvincing case illustrate limits to automatic trait nomination. [Source](https://openreview.net/forum?id=QT4i8fp6f9)

**From Sparse Readout to Mechanism: An Evidence Ladder for Affective Appraisal**

Tarunesh Sathish, Anuraag Gadehothur Karnam

An eight-dimensional gradient subspace recovered 55% of a blame-related next-token effect on held-out scenarios. The results favor a distributed, outcome-dependent account of appraisal. [Source](https://openreview.net/forum?id=JHUW2GyDY7)

**S$^2$COPE: Self-Supervised Concept Discovery via Preference Learning**

Shilong Xiang, Zirui Zhang, Chengzhi Mao

Self-supervised concept representations transferred across eight visual datasets. A medical imaging case study used them to expose spurious cues and improve robustness in the tested setting. [Source](https://openreview.net/forum?id=1zjdhKjijl)

**Testing Natural Language Autoencoder Explanations through Steering**

Gomathy Venkata Krishnan, Daniel Tabach, Aaron Ren

The relative quality of two steering methods depended on how concepts were chosen. Direct prompting achieved better scores than the tested activation methods in this evaluation. [Source](https://openreview.net/forum?id=ilrKWeqdwX)

**TWIN-SAE: Recovering Hierarchical Relations Among Sparse Autoencoder Features**

Kirill Acharya, David Chanin, Konstantinos Krampis, Eric Darve

TWIN-SAE recovered hierarchies across five synthetic regimes and transferred to independently generated worlds. These settings provide known ground truth for evaluating hierarchy recovery. [Source](https://openreview.net/forum?id=8iE730TGdU)

**Two Faces of Missing Mass: Hallucination and Discovery in Language Models**

Arda Uzunoglu, Mehrdad Farajtabar, Daniel Khashabi, Eric Nalisnick

Controlled training comparisons linked the prevalence of facts seen only once to measured discovery rates. The experiments address how training-data rarity can affect generated scientific claims. [Source](https://openreview.net/forum?id=saTFVBpyuk)

**Carving New Reasoning Paths: Activation Steering for Conceptual Exploration**

Raphaël Sarfati, Jiajun Bao, Gurbir Arora, Owen Lewis

Activation steering increased selection of assigned alternate answers by 5.42 percentage points over sampling on one evaluation. The result concerns candidate generation and leaves truth assessment separate. [Source](https://openreview.net/forum?id=ASAey62mvd)

**Dialect Fingerprints in Language Model Internals: Label-Free Discovery and Controlled Dissection of Regional Features**

Vasanth Sarathy, Timothy McKinnon

Controlled dialect tests found a feature highly selective for an Egyptian lexical marker. The broader cross-dialect interpretation remains exploratory. [Source](https://openreview.net/forum?id=VOBtY9zVmY)

**MechRL: Reinforcement Learning Agents perform Circuit Discovery for Mechanistic Interpretability**

Barsat Khadka

A learned search policy transferred circuit candidates between behaviors. Per-behavior search still had an advantage on circuit size or cost in the reported comparison. [Source](https://openreview.net/forum?id=V5LPyuWGnH)

**XFactors: Disentangled Information Bottleneck via Contrastive Supervision**

Alexandre Myara, Nicolas Bourriez, Thomas Boyer, Thomas Lemercier, Ihab Bendidi, Auguste Genovesio

Contrastive supervision aligned latent blocks to target factors and supported swapping in benchmark tests. Real-data illustrations were qualitative. [Source](https://openreview.net/forum?id=hsuY06D14x)

### Astronomy, weather, and physical models (15)

Studies use known physical quantities, survey shifts, or formal structure to examine model behavior.

**A Mechanistic Interpretability Study of an Astronomy Foundation Model**

Rachel C. Zhang, Alberto Bietti, Wes Gurnee, Alessandro Favero, Miles Cranmer

A single first-block attention head preserves most of AION-1’s multimodal redshift advantage in the tested setting, especially for dust-attenuated galaxies. The tested astrophysical operations did not explain the head’s computation. [Source](https://openreview.net/forum?id=Zk2lVgRPom)

**Activation Steering in a Jet-Tagging Transformer: Physical Concept Directions and Their Limit**

Daniel Tiourine, Savannah Jennifer Thais

Jet concepts were linearly decodable and steering moved predictions in expected directions. Strong interventions could push the representation outside physically meaningful ranges. [Source](https://openreview.net/forum?id=H8rjvgz0jV)

**Depth-Blind by Design: An Interpretability Autopsy of a Frozen Kepler Transit Classifier on TESS**

Srihari Srinivasan

A frozen transit classifier discarded absolute depth through normalization. Injection recovery was 15.7%, which limits interpretation of the null result on faint stars. [Source](https://openreview.net/forum?id=FsXDGS0hb9)

**Do Astronomical Foundation Models Know When They Will Fail?**

Vaidehi Bulusu, Mehul Goyal, Md Rabius Sany Apu, Michael J. Smith, Shashwat Sourav

Uncertainty estimates flagged some survey-transfer failures, with results varying by survey and backbone. Matching on magnitude and size still left silent failures. [Source](https://openreview.net/forum?id=kBEhsFs3ox)

**Shared Geometry Is Not Shared Physics: A Layerwise Test of the Platonic Representation Hypothesis in Astronomy**

Kshitij Duraphe, Dun Li Chan, Aravind Singaram Kannappan, Okiki Famutimi, Yaswant Sai Ejjagiri, Michael J. Smith, John F Wu

Cross-survey representation geometry aligned even where transferred redshift readouts had negative R². Similarity between embeddings provided weak evidence for a transferable physical readout. [Source](https://openreview.net/forum?id=Xw72C0uPBw)

**Auditing Learned Dynamics in Weather Models**

Skylar Gu, Christina Last

Ablating a mesh-locked GraphCast feature raised geopotential-height error. Targeted interventions also changed modeled cyclone intensification, with results tied to the studied forecasts. [Source](https://openreview.net/forum?id=yqkyXi9A3H)

**Closed-Form of the Local Galactic Potential and Stellar Distribution Function from Gaia DR3**

Indranil Das, Adam Kamoski, Dora Demiri, Brianna Nicole Isola, Hanieh Karimi, Dmitrii Zagorulia

The Gaia analysis identifies stellar number counts as an important source of information and recovers a vertical potential consistent with the classical isothermal disk in the tested setting. [Source](https://arxiv.org/abs/2609.09011)

**From Mass Spectra to Biosignatures: Interpretable Machine Learning for Life Detection on Icy Ocean Worlds**

Gabriella M. Z. Rajpoot, Solomon Hirsch, Jonathan S. Watson, Jack Hunter Waite Jr, Mark A. Sephton

Attribution on analog mass spectra surfaced nonlinear fragment interactions and one feature with a counterintuitive dependence. The work is a laboratory proof of concept. [Source](https://openreview.net/forum?id=y50tZ6zJLj)

**Gestalt: a meta-foundation model for astronomy**

Michael J. Smith, Shashwat Sourav

An unsupervised projection combined existing astronomical encoders into a shared representation. The reported assembly cost was much lower than fresh pretraining. [Source](https://openreview.net/forum?id=xuzdi2ymP6)

**Higher Order Component Attribution via Learned Surrogates in High Energy Physics**

Lauri Laatu, Aritra Bal, Benedikt Maier, Markus Klute, Michael Spannowsky

Learned surrogate functions tie component attribution to jet descriptors. The analysis asks which physical variables explain the behavior of model components. [Source](https://openreview.net/forum?id=rG5D9LyhNU)

**Interpretable Hierarchical Normalizing Flows via a Gauge-Fixed Neural Renormalization Group**

Oreoluwa Alao, Haiyun Huang, Peter Y. Lu

Gauge fixing gave independently trained flow models comparable block maps. Repeating one map transferred a critical model from size 64 to 128 without retraining. [Source](https://openreview.net/forum?id=dM1YT45PEg)

**Interpreting and Steering the Polar Vortex in a Weather Foundation Model**

Emma Kasteleyn, Ana Lucic

Latent interventions strengthened or weakened the modeled polar vortex in Aurora. The study evaluates physical consistency within the steered forecasts. [Source](https://openreview.net/forum?id=kABzV1vgxM)

**Probabilistic probes for galaxy evolution: signatures of AGN feedback via connecting the optical to the X-Ray**

Rocco Di Tella, Carolina Cuesta-Lazaro, Rebeka L. Böttger, Jason R. Reeves, Juan Rafael Martínez-Galarza

A joint probabilistic probe linked optical observations to X-ray and galaxy properties. Posterior associations were explored as potential tracers of feedback. [Source](https://openreview.net/forum?id=hrcDSIlR90)

**Testing Whether Attention Recovers Finite-Difference Stencils in PDE Transformers**

Matthew Shell

A PDE transformer’s response sometimes resembled a finite-difference update at low modes, depending on weighting. At higher modes it more closely copied the current state. [Source](https://openreview.net/forum?id=6ypqc2JAmV)

**To Infinite and Beyond: How Neural Networks Learn Compact Lie Groups, a Mechanistic Study**

Junaid Hasan, Michael Ruofan Zeng

Interventions and translation tests support representation-based composition in compact-group tasks. The studied features occupied a full coefficient space for the selected representation. [Source](https://openreview.net/forum?id=fosUuKztgI)

### Molecular and cellular models (16)

Researchers characterize biological representations and evaluate how model evidence relates to biological observations.

**AI-Generated Proteins as a Test of Sparse Feature Generalization in Protein Language Models**

Isha Harris, Elias Nehring, Gary R. Abel Jr

Sparse decompositions exposed localized signals tied to local structure, while retrieval quality varied across targets and did not consistently exceed dense or conventional baselines. [Source](https://openreview.net/forum?id=z2BPi8wPG0)

**Circuit-Guided Testing of Biology in Single-Cell Foundation Models**

Zhongqi Huang, Xinyu Bao

A single-cell model case study reported cross-donor generalization and intervention effects in donors held out from circuit selection. The evidence addresses computations within the tested checkpoint. [Source](https://openreview.net/forum?id=MGSGPPgRJe)

**Hidden non-conservativity in structure prediction models**

Jonathan R. Ouyang

The implemented denoising fields showed path dependence between conformations. This limits reading those fields as a unique scalar landscape. [Source](https://openreview.net/forum?id=3bb2CB8WHx)

**IDPInterp: Towards Interpretable Intrinsic Disorder in Protein Language Models**

Trevor Xing-Xie, Daniel Moyer

Disorder annotations associated differently with features from the two protein models. One model’s advantage on molten globule detection did not extend uniformly across disorder types. [Source](https://openreview.net/forum?id=7Lp5Z6MPCr)

**Match and Correct: A Repeated Computational Motif in Evoformer Layers**

Ishan Khire, Naren Manikandan, Tyler L. Hayes, Giri P Krishnan

Layer-wise analyses found a recurring refinement pattern in Evoformer. Ablations localized when components become important, leaving their exact computations as hypotheses. [Source](https://openreview.net/forum?id=JJivbTJk32)

**Mechanistically Explaining the Pathogenicity of 2.1 Million Missense Protein Variants through Protein Language Model Representations**

Jaanak Prashar

Model-derived variant scores correlated with functional assay readouts, with median assay-level Spearman ρ about 0.49. The atlas provides model-derived annotations for research use. [Source](https://openreview.net/forum?id=k0ALdBCZdQ)

**Protein Structure Model Embeddings Encode Interpretable Signals of Multistate Behavior**

Architesh Prasad

Latents in two structure-model families associated with conformational mobility and multistate labels. Those associations offer candidates for further validation. [Source](https://openreview.net/forum?id=uhJfzdK5wm)

**Towards Efficient Auto-Interpretability of Boltz-1 Sparse Autoencoders**

Piotr Jedryszek, Oliver M Crook

Filtering reduced explanation cost, but the automated judge favored residue-identity cues. The result highlights how judge preferences can reshape an interpretability benchmark. [Source](https://openreview.net/forum?id=uR0hymY4wV)

**When Do Protein Designs Commit? Interpreting Intermediate States During Generation**

Shayaan Uddin

Internal states predicted aspects of the final structure earlier than decoded partial structures. The initial adaptive-selection experiment showed no clear improvement. [Source](https://openreview.net/forum?id=1MkwcYmhdI)

**Probing and steering biology across Boltz-1**

Piotr Jedryszek, Oliver M Crook, Alexander G. Hasson, Adam Winnifrith, Weronika Ślesak, Toby Winnifrith, Tongmeng Xie, George Wicks

High probe accuracy and intervention response diverged in the examined protein model. The paper also shows how incomplete annotations can depress apparent probe quality. [Source](https://openreview.net/forum?id=MnBQbIyHAJ)

**Attention-guided interpretable link prediction for heterogeneous biomedical knowledge graphs**

Yongin Choi, Szilvia Kiriakov, Maria Chikina, Ranjit Randhawa, Mark I Cockett

A heterogeneous knowledge-graph model recovered some future clinical links in a time-split test. Explanatory paths were checked through motif benchmarks and literature review. [Source](https://openreview.net/forum?id=SsT5iYU2dw)

**Exact Per-Gene Attribution Rankings for Bacterial Phenotype Prediction**

Max Wolff, Adrián A. Davín, Shinichi Sunagawa

Gene attribution varied with embedding layer and highlighted some biologically plausible inputs to phenotype predictions. The rankings describe model dependence. [Source](https://openreview.net/forum?id=5HRRGeuHCh)

**Extracting and Steering Ensemble and Structural Properties in BioEmu**

Ryan Yu, Soojung Yang, Jason Liu, Grant M. Rotskoff

Internal activations predicted ensemble properties from individual samples. The analysis illustrates why prediction and intervention tests answer different questions about learned representations. [Source](https://openreview.net/forum?id=NCb9wvBYZC)

**Generative Latent Priors for Interpreting and Steering Protein Language Models**

Daniel Hinjos, Lucia Urcelay

The paper compares sparse features and a learned prior as accounts of protein-model representations. It documents a trade-off between shifting model outputs and retaining structural plausibility. [Source](https://openreview.net/forum?id=tPQX48FbFF)

**Interpreting Latent Protein Language Model Features with Geometric Annotations**

Siddharth Setlur, Djordje Mihajlovic, Darrick Lee

Geometric labels extended sparse-feature annotation coverage and exposed finer substructure within broad annotations. Associations varied in strength across features. [Source](https://openreview.net/forum?id=vffNPE6qJ6)

**Sparse Autoencoder Features Causally Influence Active-Site Token Predictions**

Amartya Hatua, Ashley Nicole Babjac, Adrienne Hoarfrost

The study compares sparse-feature associations with intervention effects and reports evidence that selected features contribute to predictions at annotated functional positions. Its conclusion concerns predictions inside the model. [Workshop roster](https://interpretability4discovery.github.io/papers.html)

### Clinical and neural systems (10)

Applications cover clinical predictions, brain and tissue representations, and hypotheses for independent validation.

**Decodable but Unreported: Probing, Attention, and Steering on a CT Report Generator**

Vissuta Gunawan Lim

CT report steering was finding-specific. Metadata alone explained much of the probe performance, and one intervention added a finding at similar rates in reported-negative and missed cases. [Source](https://openreview.net/forum?id=iLxpvpAOsr)

**From Brain Networks to Logical Rules: Monotonic GNNs for Alzheimer’s Disease**

Thomas Andrews, David Jaime Tena Cucala, Sara Ahmadi-Abhari, Alessandra Russo

A monotonic graph model yielded an initial logical rule over brain networks. Formal faithfulness establishes what the model does on its inputs, while the rule’s disease validity requires separate evidence. [Source](https://openreview.net/forum?id=HiY4iNu0H9)

**Grow-and-Compress: Panel-Aware Discovery of Compact,  Interpretable ECG Marker Panels**

Vivek Kumar Singh, Tiziano Passerini, Mehmet Akif Gulsun, Puneet Sharma

Compact ECG panels gained roughly 0.03–0.04 AUROC over single-marker aggregation at matched sizes. Comparable panels emerged after removing the black-box proposer. [Source](https://openreview.net/forum?id=nLTuzN0xEJ)

**Interpretable Phenotype Discovery Using Temporal Risk-Aware Clustering**

asal roudbari, Pascal Van Hentenryck, Reza Zandehshahvar

Temporal risk-aware clustering produced candidate progression patterns beyond preset labels in one research cohort. Cohort transfer is an open question. [Source](https://openreview.net/forum?id=0mTL31YTkA)

**Interpreting Latent Disease Neighborhoods for Evidence-Efficient Phenotype Completion**

Tarunesh Sathish, Manas Gaur

A language-model retrieval strategy predicted later phenotype curation more precisely than lexical and embedding baselines. The time split leaves possible pretraining exposure unresolved. [Source](https://openreview.net/forum?id=ggXrBdpSgd)

**Characterizing Brain Connectivity Alterations via Multimodal MRI Fusion in Alzheimer’s Disease**

Yanteng Zhang, Huan Yu, YUXIANG WEI, Yizhuo He, Anees Abrol, Vince D. Calhoun

Combining structural and functional MRI across scales improved diagnostic prediction against the study’s single-modality and single-scale baselines. [Source](https://openreview.net/forum?id=ilDqTY7tc2)

**Distilling Temporal Representations into Interpretable Switching State-Space Models**

Harsh Deep, Seunghyeon Kim, Fareed Sheriff, Shiv Shankar, Ardavan Saeedi, Li-wei H. Lehman

Distillation recovered known dynamics in simulation. On ICU trajectories, learned states were associated with outcomes and cardiovascular patterns, with physiological validation still needed. [Source](https://openreview.net/forum?id=H14W1nNcFk)

**Interpretability nominates a testable hypothesis from an fMRI foundation model: a proof of concept with sparse-feature attribution**

Payman Roghani

Three prespecified fMRI features approached the full model’s prediction correlation on 280 held-out people (0.218 versus 0.222). The result nominates a hypothesis for independent study. [Source](https://openreview.net/forum?id=0KplE7FkqO)

**Interpreting Shared-Private Neural Representations Reveals Preferential Cross-Region Reorganization under Deep Brain Stimulation**

Rahil Soroushmojdehi, Sina Javadzadeh, Mehrnaz Asadi, Terence Sanger

Shared neural latents changed more under stimulation than region-specific latents in the recorded network. An alternative representation reproduced the decoding pattern. [Source](https://openreview.net/forum?id=DsMSfX37sh)

**SpatialCell-JEPA: do pathology foundation-model cell embeddings already encode neighborhood context?**

Sunho Park, Max Van Belkum, Minji Kim, Jean Rene Clemenceau, Seock-Jin Chung, Yoon Ho Choi, Sung Hak Lee, Tae Hyun Hwang

A neighborhood prediction objective changed cell-type readouts locally, with greater uncertainty at interfaces. The original pathology embedding already carried substantial neighborhood information. [Source](https://openreview.net/forum?id=NbbmufMuWd)

### Dynamics, decisions, and ground truth (14)

These studies use equations, known rules, benchmark behaviors, or feasible counterfactuals to evaluate explanations.

**Decoding Hidden Layer Dynamics: Linear Probes as a Drop-in Upgrade for Neural ODE-SINDy Equation Discovery**

Atishay Jain, Saksham Jain, Adrita Kundu, Suparno Mukhopadhyay

Probing a hidden layer of a neural ODE improved equation-discovery efficiency under noisy observations. The authors relate much of the decodability to architecture. [Source](https://openreview.net/forum?id=fAejfwMz7G)

**Harmonic Circuit: Chord Progression Lies in a Sparse Principal Information Flow in Symbolic Music Models**

Ruiji Yu, Gus Xia

Interventions on an extracted sparse subnetwork support a role in a specific chord progression. The test concerns the studied symbolic music models and harmonic pattern. [Source](https://openreview.net/forum?id=AoKRurmxEl)

**Mechanistic Interpretability of Financial Time-Series Transformers via Sparse Autoencoders**

Nikhil Verma, Jianguo Liu

Causally filtered features recovered modest positive forecast skill in the tested financial benchmark. Improvement varied by asset and horizon. [Source](https://openreview.net/forum?id=2rXQHReBlH)

**Recovered or Memorized? Investigating Dynamical Consistency and Faithfulness in World Model Latents**

Jerome Francisco, Kyle Deng, George Flint, Kevin Zhu

A low-dimensional world-model latent met several intervention-based sufficiency criteria, while substantial discrepancies with simulator dynamics remained. [Source](https://openreview.net/forum?id=eOBZW0feVM)

**Standardized human tests show that most vision models are face-blind**

Kushal Reddy Dudipala, Florencia Martinez-Addiego, Dobromir Rahnev, Bradley Duchaine, Apurva Ratan Murty

On standardized human face-recognition tests, most tested vision models performed poorly. Unit interventions separated viewpoint-dependent and viewpoint-tolerant contributions in the tested models. [Source](https://openreview.net/forum?id=OlXFE1sN1R)

**What Do RL Spacecraft Guidance Policies Learn? Symbolic Distillation against a Known Control Law**

Joun Won

Symbolic distillation recovered a local steering form resembling Q-law. Its agreement was strongest near the target and partly attributable to the training objective. [Source](https://openreview.net/forum?id=XTuN0nml2m)

**Behavioral and Mechanistic Interpretability Suggest Muscle-Synergy-Like Control Structure in Gait Policies**

Daisuke Yasui, Toshitaka Matsuki, Hiroshi Sato

A decomposition of locomotion policies isolated joint-control components and retained at least 89% of original reward. Similarity to animal muscle synergies remains an analogy to test. [Source](https://openreview.net/forum?id=b3zgnAm4ho)

**Do Transformers Learn to Count Cards?**

William Feng, Ethan Lou, Aryan Sharma

The running count was decodable even in a count-blind training condition. The model in that condition did not use it to improve bets. [Source](https://openreview.net/forum?id=e34V9FLsoM)

**How Much Does the Wrong SAE Cost? Calibrating Quality Metrics Against Board-Game Ground Truth**

Sofia B Sartori

Against board-game ground truth, imperfect dictionary rankings still delivered small practical selection shortfalls for the strongest candidates. This motivates evaluating the cost of selection errors. [Source](https://openreview.net/forum?id=GxdFSvWwU1)

**Interpretable MARL Models a Developmental Transition in Zebrafish Social Behavior**

Linran Wei, Nathan Wu, Satpreet H. Singh, Sonja Johnson-Yu, Roy Harpaz, Florian Engert, Kanaka Rajan

Learned multi-agent models reproduced developmental differences in zebrafish social trajectories and identified candidate changes in how local visual information shapes behavior. [Source](https://openreview.net/forum?id=UdHx7UPCWR)

**PACE: Diagnosing Action Aliasing in Concept-Bottleneck Policies Before Retraining**

Shalini Sushri

The diagnosis localized teacher-state action ambiguity in a concept bottleneck. Its predictive value depends on the failing policy reaching those states. [Source](https://openreview.net/forum?id=82skPGPgc5)

**Solved Games as Ground Truth for Concept Discovery**

David Y. Liu

A committed solved-game experiment returned a negative result beyond a known heuristic. Longer exploratory runs found some directions beyond the heuristic with random controls. [Source](https://openreview.net/forum?id=hYTOud7Syk)

**Stop Assuming Every Dataset Is Governed by a Useful Equation: Rethinking Symbolic Regression for Scientific Discovery**

Krzysztof Kacprzyk, Mihaela van der Schaar

The position paper argues that symbolic regression should be judged on scientific usefulness under realistic constraints, including mixed inputs and cognitive cost. [Source](https://openreview.net/forum?id=abMKV2U7KL)

**Who’s to Blame? Causal Responsibility Attribution for Macro Placement**

Jayvant Rajesh

Feasible counterfactual repairs provided a ground truth for macro-placement responsibility. Saliency rankings transferred poorly when the available repair set changed. [Source](https://openreview.net/forum?id=Kv6D5eeJ9B)
