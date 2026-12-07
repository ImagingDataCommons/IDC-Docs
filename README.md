# Welcome!

{% hint style="warning" %}
**New: query IDC from your large language model (LLM) assistant in plain conversation — see** [**Using IDC with an LLM assistant**](agents/README.md) **— or call the** [**REST API (v3)**](api/README.md) **directly.**
{% endhint %}

[**NCI Imaging Data Commons** **(IDC)**](https://imaging.datacommons.cancer.gov) is a cloud-based environment containing publicly available cancer imaging data co-located with analysis and exploration tools. IDC is a node within the broader NCI [Cancer Research Data Commons (CRDC)](https://datacommons.cancer.gov/) infrastructure that provides secure access to a large, comprehensive, and expanding collection of cancer research data.

## IDC in numbers

IDC data release **v25** (September 26, 2026) contains:

* **179** collections and **26** analysis results
* **86,362** patients, **168,507** studies, **1,044,191** series and **58.8 million** files
* **99.9 TB** of data, 97% of it under a CC BY license that allows commercial use (see [Licensing and attribution](data/licensing.md))

| Data type | Collections | Patients | Size |
| --- | ---: | ---: | ---: |
| Radiology and other images | 144 | 66,248 | 29.4 TB |
| Slide microscopy (pathology) | 73 | 22,646 | 49.0 TB |
| Annotations, segmentations and other derived data | 101 | 48,257 | 21.5 TB |

A collection or a patient can have data of more than one type, so the rows add up to more than the totals above.

```mermaid
%%{init: {"themeVariables": {"pie1": "#257de0", "pie2": "#f47230", "pie3": "#00b894"}}}%%
pie showData
    title Data in IDC by type (TB)
    "Radiology and other images" : 29.4
    "Slide microscopy (pathology)" : 49.0
    "Annotations, segmentations and other derived data" : 21.5
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#257de0"}}}}%%
xychart-beta horizontal
    title "Patients with each kind of data (top 10 DICOM modalities)"
    x-axis ["Segmentations (SEG)", "CT", "Structured reports (SR)", "Slide microscopy (SM)", "Mammography (MG)", "MR", "Microscopy annotations (ANN)", "RT structure sets (RTSTRUCT)", "PET", "Computed radiography (CR)"]
    y-axis "Patients" 0 --> 45000
    bar [43824, 39512, 29065, 22646, 17026, 8259, 5713, 4256, 2587, 1713]
```

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#257de0"}}}}%%
xychart-beta
    title "Size of the current data by the release that added it (TB, cumulative)"
    x-axis ["v1", "v2", "v3", "v4", "v5", "v6", "v7", "v8", "v9", "v10", "v11", "v12", "v13", "v14", "v15", "v16", "v17", "v18", "v19", "v20", "v21", "v22", "v23", "v24", "v25"]
    y-axis "TB" 0 --> 100
    line [0.7, 4.9, 4.9, 16.0, 18.5, 18.5, 20.9, 37.0, 39.9, 44.2, 44.3, 44.3, 44.3, 44.3, 45.0, 48.4, 51.3, 66.3, 78.8, 85.5, 87.5, 93.1, 93.6, 99.3, 99.9]
```

**New in v25** (details in the [data release notes](data/data-release-notes.md)):

* 2 new collections: [FDG-PET-CT-Lesions](https://doi.org/10.7937/gkr0-xv29), [QIN-SARCOMA](https://doi.org/10.7937/k9/tcia.2016.fxl9sess)
* 2 new analysis results: [LIDC-IDRI-like Multi-Reader annotations of lung nodules on NLST CT scans](https://doi.org/10.7937/y2dx-e334), [RCC-AID: DICOM-converted kidney, mass and cyst annotations for the TCGA renal cell carcinoma collections](https://doi.org/10.5281/zenodo.22284133)
* 66 existing collections with new or revised series

_This section is updated automatically for each IDC data release._

## Highlights

* **>95 TB of data**: IDC contains radiology, brightfield (H\&E) and fluorescence slide microscopy images, along with image-derived data (annotations, segmentations, quantitative measurements) and accompanying clinical data
* **free**: all of the data in IDC is publicly available: no registration, no access requests
* **commercial-friendly**: >95% of the data in IDC is covered by the permissive CC-BY license, which allows commercial reuse (small subset of data is covered by the CC-NC license); IDC metadata records the license for each individual DICOM series, so you can check and follow the rules for exactly the data you selected - see [Licensing and attribution](data/licensing.md)
* **cloud-based**: all of the data in IDC is available from both Google and AWS public buckets: fast and free to download, no out-of-cloud egress fees
* **harmonized**: all of the images and image-derived data in IDC is harmonized into standard DICOM representation

## Functionality

IDC is as much about data as it is about what you can do with the data! We maintain and actively develop a variety of tools that are designed to help you efficiently navigate, access and analyze IDC data:

* **exploration**: start with the [IDC Portal](https://portal.imaging.datacommons.cancer.gov/explore/) to get an idea of the data available
* **visualization**: examine images and image-derived annotations and analysis results from the convenience of your browser using integrated OHIF, VolView and Slim open source viewers
* **programmatic access**: use [`idc-index` python package](https://github.com/ImagingDataCommons/idc-index) to perform search, download and other operations programmatically, or the language-agnostic [REST API](api/README.md) over plain HTTP
* **LLM assistants**: give Claude or any other agent access to IDC — with the [hosted MCP server](mcp/README.md) or the [IDC agent skill](agents/skill/README.md) — to discover, subset, and download IDC data in plain conversation (see [Using IDC with an LLM assistant](agents/README.md))
* **cohort building**: use rich and extensive metadata to build subsets of data programmatically using `idc-index` or BigQuery SQL
* **download**: use your favorite S3 API client or `idc-index` to efficiently fetch any of the IDC files from our public buckets
* **analysis**: conveniently access IDC files and metadata from the tools that are cloud-native, such as Google Colab; fetch IDC data directly into 3D Slicer using [SlicerIDCBrowser extension](https://github.com/ImagingDataCommons/SlicerIDCBrowser/)

{% hint style="info" %}
The overview of IDC is available in this open access publication. If you use IDC, please acknowledge us by citing it!

> Fedorov, A., Longabaugh, W. J. R., Pot, D., Clunie, D. A., Pieper, S. D., Gibbs, D. L., Bridge, C., Herrmann, M. D., Homeyer, A., Lewis, R., Aerts, H. J. W., Krishnaswamy, D., Thiriveedhi, V. K., Ciausu, C., Schacherer, D. P., Bontempi, D., Pihl, T., Wagner, U., Farahani, K., Kim, E. & Kikinis, R. _National Cancer Institute Imaging Data Commons: Toward Transparency, Reproducibility, and Scalability in Imaging Artificial Intelligence_. RadioGraphics (2023). [https://doi.org/10.1148/rg.230180](https://doi.org/10.1148/rg.230180)
{% endhint %}
