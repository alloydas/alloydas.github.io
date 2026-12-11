---
layout: page
title: Seeing Seizures
description: Large-scale benchmark of video vs. EEG deep learning for rodent seizure detection and severity grading
img: assets/img/seeing_seizures.jpg
importance: 3
category: work
venue: "WACV 2027 Workshop · arXiv"
year: 2026
theme: "Neuroscience"
featured: true
project_page: "https://alloydas.github.io/EEG-seizure-classification/"
paper: "https://arxiv.org/abs/2610.22566"
tagline: "17 video and EEG models, 525 hours of synchronized recordings: which signal best detects and grades seizures?"
chart:
  echarts: true
---

**Seeing Seizures** is a large-scale empirical study of video and EEG deep learning for automated rodent seizure detection and Racine-scale severity grading. Ten video backbones and seven EEG models are trained under one matched protocol on a synchronized video–EEG cohort, so the two modalities can be compared head to head.

**Authors:** **Alloy Das**\*, Shreyan Ganguly, Nyzil Massey, Hung Phi Doan, Zhanhong Jiang, Thimmasettappa Thippeswamy, Soumik Sarkar
<br><small>Iowa State University · Arkansas State University (N. Massey) · \*Corresponding author</small>

**🎉 Accepted:** the short paper _Seeing Seizures: Video-Based Detection and Behavioral Severity Classification in Rodents_ will be presented at the [Vision for Biomedical Discovery workshop (CVPath + Vision4Neuro)](https://cvpath-vision4neuro.github.io/wacv2027/) at **WACV 2027** (January 4, 2027, Lake Buena Vista, Florida) · [Poster]({{ '/assets/pdf/Seeing_Seizures_WACV2027_poster.pdf' | relative_url }})

**Full study:** [arXiv:2610.22566](https://arxiv.org/abs/2610.22566) · [PDF](https://arxiv.org/pdf/2610.22566) · [Project page](https://alloydas.github.io/EEG-seizure-classification/) · [Code](https://github.com/alloydas/EEG-seizure-classification) · [LinkedIn post](https://www.linkedin.com/posts/alloy-das-a512a916b_computervision-deeplearning-neuroscience-share-7518759924739227648-UAa0/)

{% include figure.liquid loading="eager" path="assets/img/seeing_seizures.jpg" class="img-fluid rounded z-depth-1" caption="Overview: synchronized video–EEG cohort (left) and the benchmark: clip extraction, video-only and EEG-only model families, and held-out-animal generalization (right)." %}

### Dataset

- **20 rats** in a soman-induced epilepsy model, **~525 hours** of synchronized video + EEG across **601 sessions**
- **24,131 paired clips**: 11,934 expert-graded seizure clips (Stages 2–5) and 12,197 same-session non-seizure clips
- Session-exclusive splits for the main benchmark, plus subject-exclusive 5-fold splits that hold out whole animals

{% include figure.liquid loading="lazy" path="assets/img/seizures_paired.jpg" class="img-fluid rounded z-depth-1" caption="A paired Stage 3 seizure: four video frames (top) and the matching single-channel EEG trace with the ictal discharge (bottom)." zoomable=true %}

### Tasks

- **Detection**: seizure vs. non-seizure
- **3-class grading**: none / mild (Stages 2–3) / severe (Stages 4–5)
- **5-class grading**: non-seizure + Racine Stages 2, 3, 4, 5

{% include figure.liquid loading="lazy" path="assets/img/seizures_stages.jpg" class="img-fluid rounded z-depth-1" caption="Filmstrips for each seizure stage (S2–S5): five frames per clip, left to right in time. Severity is defined by visible behavior." zoomable=true %}

### Results

Macro-F1 (mean ± sd over five seeds, matched 12-epoch budget), best model per family:

| Model                | Detection    | 3-class      | 5-class      |
| -------------------- | ------------ | ------------ | ------------ |
| SlowFast-R50 (video) | 0.974 ± .002 | 0.789 ± .009 | 0.675 ± .008 |
| X3D-M (video)        | 0.969 ± .002 | 0.794 ± .005 | 0.586 ± .003 |
| TCN (EEG)            | 0.978 ± .001 | 0.767 ± .007 | 0.563 ± .012 |
| GRU (EEG)            | 0.974 ± .003 | 0.750 ± .010 | 0.560 ± .005 |

EEG is marginally better at detecting _whether_ a seizure happens, but video clearly wins at grading _how severe_ it is, since Racine stages are defined by visible behaviour (rearing, falling, forelimb clonus).

```echarts
{
  "backgroundColor": "transparent",
  "tooltip": { "trigger": "axis" },
  "legend": { "data": ["Best video (SlowFast-R50)", "Best EEG (TCN)"], "top": "2%" },
  "grid": { "left": "3%", "right": "4%", "bottom": "3%", "containLabel": true },
  "xAxis": { "type": "category", "data": ["Detection", "3-class", "5-class"] },
  "yAxis": { "type": "value", "name": "Macro-F1", "min": 0.5, "max": 1 },
  "series": [
    {
      "name": "Best video (SlowFast-R50)",
      "type": "bar",
      "data": [0.974, 0.789, 0.675],
      "itemStyle": { "color": "#2fa868", "borderRadius": [4, 4, 0, 0] }
    },
    {
      "name": "Best EEG (TCN)",
      "type": "bar",
      "data": [0.978, 0.767, 0.563],
      "itemStyle": { "color": "#b4530a", "borderRadius": [4, 4, 0, 0] }
    }
  ]
}
```

- **Unseen animals**: on subject-exclusive splits detection stays high (video 0.948, EEG 0.972 macro-F1), but 5-class grading drops to 0.475 (video) and 0.404 (EEG), so grading animals the model has never seen is still hard
- **Model size**: detection barely depends on the backbone. X3D-M (4M params) reaches 0.969 vs. 0.971 for R(2+1)D-18 (33M)
- **External validation**: 0.979 mean seizure-class F1 (0.972 MCC) with subject-wise 5-fold evaluation on the public RodEpil benchmark, after re-encoding the videos to remove frame-rate shortcuts
- **Explainability**: Grad-CAM on R(2+1)D-18 puts the activation on the animal during seizure clips

<div class="row">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid loading="lazy" path="assets/img/seizures_modelsize.jpg" class="img-fluid rounded z-depth-1" caption="Detection macro-F1 versus model size: X3D-M (4M parameters) matches models eight times larger." zoomable=true %}
  </div>
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid loading="lazy" path="assets/img/seizures_gradcam.jpg" class="img-fluid rounded z-depth-1" caption="Grad-CAM for R(2+1)D-18: activation concentrates on the animal in seizure clips and stays diffuse in non-seizure clips." zoomable=true %}
  </div>
</div>

{% include figure.liquid loading="lazy" path="assets/img/seizures_animals.jpg" class="img-fluid rounded z-depth-1" caption="A single frame from six different animals: appearance and posture vary across subjects, which makes unseen-animal grading hard." zoomable=true %}

This study builds on the [Seizure Video–EEG Synchronisation]({{ '/projects/14_project/' | relative_url }}) data pipeline. Work done at [SCSLab, Iowa State University](https://self-aware-complex-systems-lab.github.io/).
