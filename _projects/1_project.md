---
layout: page
title: CropCode
description: Inverse procedural modeling of occluded row crops from any mix of RGB, depth and point clouds
img: assets/img/cropcode_teaser.jpg
importance: 1
category: work
venue: "arXiv 2026 · Under review"
year: 2026
theme: "3D & Agriculture"
featured: true
project_page: "https://alloydas.github.io/CropCode/"
redirect: "https://alloydas.github.io/CropCode/"
paper: "https://arxiv.org/abs/2612.13988"
code: "https://anonymous.4open.science/r/CropCode"
tagline: "Recover a complete, editable 3D plant from one photo, depth map or partial scan, even inside a crowded crop row."
related_publications: false
chart:
  echarts: true
---

**CropCode** recovers a **complete procedural model of a crop plant** from any subset of RGB, depth and point-cloud observations, in a single forward pass. It works for maize and sorghum, including plants that are heavily occluded by their neighbours in a crop row. The output is not a point cloud but the plant's "recipe": leaf count, insertion heights, leaf angles and surface geometry. A procedural generator then turns that recipe into complete, editable 3D geometry in milliseconds.

**Paper:** _CropCode: Inverse Procedural Modeling of Occluded Row Crop Geometry from Sparse Multimodal Field Observations_<br>
Alloy Das, Yongyun Song, Jorge Vazquez, Talukder Zaki Jubery, Antriksh Srivastava, Muhammad Arbab Arshad, Adarsh Krishnamurthy, Soumik Sarkar, Bedrich Benes, Baskar Ganapathysubramanian

[[arXiv](https://arxiv.org/abs/2612.13988)] [[PDF](https://arxiv.org/pdf/2612.13988)] [[Project page](https://alloydas.github.io/CropCode/)] [[Code](https://anonymous.4open.science/r/CropCode)] [[FieldScan dataset](https://huggingface.co/anonymoussubmission257/CropCode)] [[LinkedIn post](https://www.linkedin.com/posts/alloy-das-a512a916b_computervision-3dvision-agriculturalai-ugcPost-7536879804214562816-Lvw7/)]

**Status:** arXiv preprint (2612.13988), under peer review · Part of my PhD research at [SCSLab, Iowa State University](https://self-aware-complex-systems-lab.github.io/)

### Problem

Row crops are an extreme case of thin, occluded 3D structure. A maize leaf is centimetres wide, millimetres thick and up to a metre long, and it interleaves with the leaves of neighbouring plants. In our simulated maize rows, neighbours make up **59–68% of the plant pixels**. Field robots usually capture just one photo, one noisy depth map or one partial point cloud per plant.

Standard 3D completion methods are built for compact, convex objects, and the Chamfer distance used to train them barely notices missing thin leaves. Recovering geometry first and measuring traits afterwards is also fragile. When our own model generates a point cloud from an image and then reads the plant parameters from that cloud, it gets the leaf count within one leaf on only **30% of sorghum** and **7% of maize** plants.

### Why a procedural model?

- **Compact:** a few kilobytes instead of megabytes.
- **Interpretable and auditable:** every parameter is a biologically meaningful trait that can be checked against measurements.
- **Editable and simulation-ready:** the generator always produces watertight, structurally valid plants.
- **Accepts priors:** known traits, such as growth stage, can be supplied alongside the sensor data.

### Method: one pretraining, two specializations

The procedural plant generator is used both as the **training data** and as the **output space**.

1. **All-modality masked pretraining.** A ViT-Base masked autoencoder (114M params) builds on EmbodiedMAE with a fourth stream for the procedural parameters. RGB and depth each become 196 patches, and point clouds become 196 PointNet-encoded neighbourhoods. The parameters become one plant token plus one token per leaf slot, embedded as continuous numbers. During training, 80% of all tokens are masked, and a Dirichlet draw decides how the visible tokens are split across streams. One network therefore learns to fill in the missing streams from any sensor combination. Training runs for 1,000 epochs on 15,000 generated plants per species.
2. **Thin-geometry loss.** A plain Chamfer loss lets the decoder pile points onto the thick stem and skip the leaf blades. Instead, a **quality-aware loss** focuses gradients on poorly reconstructed regions, and a **Sinkhorn divergence** pushes the points to cover the whole plant. Together they give a higher F1 than either loss alone.
3. **Specialization A: single-sensor distillation.** A frozen four-stream teacher is distilled into students that see only one sensor. The students match the teacher's latent vector and decoder features.
4. **Specialization B: row-occlusion fine-tuning.** The pretrained model is fine-tuned on simulated crop rows, with supervision on the occluded target plant only. It gets **no bounding box or mask**, so it has to find the target plant in the row by itself.

### Data: a procedural field-data engine

We release this data as **FieldScan**, a 30,000-plant, two-species benchmark with exact procedural ground truth.

- **30,000 plants** (15,000 maize and 15,000 sorghum) with four aligned streams per view: RGB, metric depth, point cloud and exact procedural parameters. Each plant is rendered from ten views at 1024×1024.
- **Simulated crop rows.** Each target plant sits between two neighbours 0.15 m apart, at ten row orientations. An **articulated contact solver** models each leaf blade as a chain of 8 cm jointed segments, so neighbouring leaves bend around each other instead of passing through. The solver converged on all 300,000 row orientations.
- **Rows assembled from real plants.** Procedural models of 520 real maize plants (from MaizeField3D) and 30 laser-scanned real sorghum plants, 2.2–5.3 m tall.

### Results

**Neighbour occlusion in crop rows.** Below, the same test plants are reconstructed in isolation and inside rows. The table reports target Chamfer distance in 10⁻⁴ m² and leaf-parameter MAE, with all three sensors as input.

| Model                              | Maize: Row Chamfer ↓ | Maize: Row MAE ↓ | Sorghum: Row Chamfer ↓ | Sorghum: Row MAE ↓ |
| ---------------------------------- | -------------------- | ---------------- | ---------------------- | ------------------ |
| Isolated control (no row training) | 29.0                 | 0.093            | 133.8                  | 0.096              |
| Pretrained, zero-shot              | 29.6                 | 0.093            | 230.5                  | 0.114              |
| Row fine-tuned (ours)              | **4.0**              | **0.052**        | **30.7**               | **0.061**          |

Row fine-tuning removes **92% (maize)** and **85% (sorghum)** of the error that occluding neighbours introduce.

The realism of the training occlusion matters a lot. Here is maize row F1 at 10 mm for four kinds of training occlusion:

```echarts
{
  "backgroundColor": "transparent",
  "tooltip": { "trigger": "axis" },
  "grid": { "left": "3%", "right": "4%", "bottom": "3%", "containLabel": true },
  "xAxis": { "type": "category", "data": ["Plant alone", "Bézier leaf occluders", "Unbent 3D neighbours", "Contact-solved rows"] },
  "yAxis": { "type": "value", "name": "F1 @ 10 mm", "min": 0, "max": 1 },
  "series": [
    {
      "type": "bar",
      "barMaxWidth": 48,
      "data": [0.416, 0.552, 0.717, 0.789],
      "itemStyle": { "color": "#4f8ef7", "borderRadius": [4, 4, 0, 0] },
      "label": { "show": true, "position": "top" }
    }
  ]
}
```

**Rows built from real plants.** Zero-shot, the row fine-tuned model beats both the pretrained model and the isolated control on maize rows. It still struggles with plants taller than the synthetic training range, since 83% of the real maize plants are taller than the tallest synthetic one. After fine-tuning on 75% of the real plants, the held-out maize results improve as follows:

- Median **height error drops from 36% to 1.6%**.
- **Leaf count within one leaf rises from 45% to 70%**.
- Chamfer distance falls from 59.5 to 19.7 (maize) and from 2,113 to 79.4 (sorghum, ×10⁻⁴ m²).
- Inference takes **10.6 ms per camera stop**.

**Single-sensor reconstruction of isolated plants.** From just one RGB image, depth map or point cloud, the predicted leaf count is within one leaf for **91–100%** of plants, and height error is **2–5%**:

| Input                               | Sorghum: leaves ±1 ↑ | Sorghum: height err ↓ | Maize: leaves ±1 ↑ | Maize: height err ↓ |
| ----------------------------------- | -------------------- | --------------------- | ------------------ | ------------------- |
| RGB                                 | 0.909                | 0.036                 | 0.973              | 0.045               |
| Depth                               | 0.956                | 0.026                 | 0.972              | 0.046               |
| Point cloud                         | **0.998**            | **0.022**             | **0.986**          | **0.043**           |
| Two-stage: RGB → cloud → parameters | 0.301                | 0.221                 | 0.066              | 0.131               |

Training on all modalities helps every single sensor. Distillation cuts the cross-modal generation loss by **30% in sorghum** and **44% in maize**. Sorghum RGB-to-parameter error drops by 76%.

**Comparison with published encoders.** In linear probes on frozen features (validation R²), our encoder beats DINOv2, MultiMAE, Point-MAE and EmbodiedMAE on every probed trait in both species. The margin is largest in maize:

```echarts
{
  "backgroundColor": "transparent",
  "tooltip": { "trigger": "axis" },
  "legend": { "top": "2%" },
  "grid": { "left": "3%", "right": "4%", "bottom": "3%", "containLabel": true },
  "xAxis": { "type": "category", "data": ["Height", "Leaf angle", "Leaf curl", "Stem radius"] },
  "yAxis": { "type": "value", "name": "Maize probe R²", "min": 0, "max": 1 },
  "series": [
    { "name": "DINOv2", "type": "bar", "data": [0.561, 0.816, 0.072, 0.588], "itemStyle": { "color": "#c9c9c9" } },
    { "name": "Point-MAE", "type": "bar", "data": [0.509, 0.863, 0.199, 0.426], "itemStyle": { "color": "#e0a96d" } },
    { "name": "EmbodiedMAE", "type": "bar", "data": [0.528, 0.823, 0.139, 0.428], "itemStyle": { "color": "#7fcfe8" } },
    { "name": "Ours", "type": "bar", "data": [0.747, 0.967, 0.739, 0.841], "itemStyle": { "color": "#4f8ef7" } }
  ]
}
```

{% include figure.liquid loading="lazy" path="assets/img/embodiedmae_results.jpg" class="img-fluid rounded z-depth-1" caption="Masked reconstruction of validation plants: RGB and depth ground truth, masked input, the model's reconstructions and the recovered point clouds." %}

### Limitations

All sensor inputs are rendered, including those for rows built from real plants, so testing on real field captures is still future work. The model can only express what the procedural generator can express, so anomalies such as disease or broken stems are mapped to the nearest valid plant. Plants outside the synthetic size range need a better generator or fine-tuning on real plants.
