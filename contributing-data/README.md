# Contributing data

{% hint style="info" %}
**Not sure how your data can come into IDC?** The [IDC submission helper](https://imagingdatacommons.github.io/submission-helper/) asks up to four questions, names the route that fits your data, and drafts your first email to IDC.
{% endhint %}

IDC hosts public, de-identified cancer imaging data and image-derived data, all in DICOM format. This page explains the ways data gets into IDC. The pages in this section cover:

* [Requirements](requirements.md): what IDC requires of a contribution
* [Contribution process](contribution-process.md): the steps from the first email to publication
* [Annotating images in IDC](annotating-images-in-idc.md): how to annotate or analyze images in IDC so that the results can be converted to DICOM
* [Preparing data in DICOM](preparing-data-in-dicom.md): guidance and tools for converting data yourself

Once your data is in IDC:

* it can be searched and viewed in the [IDC Portal](https://portal.imaging.datacommons.cancer.gov/explore/), next to the rest of IDC's collections
* all of its DICOM metadata can be searched with SQL, together with the metadata of every other IDC collection
* it can be downloaded free of charge and without login from public cloud buckets, using [idc-index](../data/downloading-data/downloading-data.md) and other [standard tools](../data/downloading-data/)
* LLM assistants can find it, select subsets of it and generate download commands through the [IDC MCP server and agent skill](../agents/README.md)
* the dataset has a DOI and can be cited, and every file carries that DOI, so users of your data are pointed to the citation

## Find your route

The [IDC submission helper](https://imagingdatacommons.github.io/submission-helper/) asks up to four questions, names the route that fits your data and, for the routes that start with an email to IDC, drafts that email for you. The table gives the same answers in short.

| Your data | Route |
| --- | --- |
| Annotations or analysis results for images already in IDC | [Directly to IDC](#directly-to-idc) |
| New pathology slides that you can de-identify, or that are de-identified already | [Directly to IDC](#directly-to-idc) |
| New radiology images in DICOM | [Through TCIA](#through-tcia) |
| New pathology slides that you cannot de-identify | [Through TCIA](#through-tcia) |
| New radiology images in another format, such as NIfTI, NRRD, PNG or JPEG | IDC cannot take them. See [DICOM format](requirements.md#dicom-format) |
| New images of another kind | Email IDC first |
| A public dataset made by others | [Suggest it to IDC](#suggest-an-existing-dataset) |

On every route, the data must be public, to anyone, from the day IDC releases it. IDC cannot host data that needs registration, approval or a data use agreement. If the data must wait until your paper is published, see [Data that must wait for a paper](requirements.md#data-that-must-wait-for-a-paper).

If your situation does not fit these routes, email [support+submissions@canceridc.dev](mailto:support+submissions@canceridc.dev) and describe your data.

## Ways data gets into IDC

There are three routes:

* [**through The Cancer Imaging Archive (TCIA)**](#through-tcia)
* [**directly to IDC**](#directly-to-idc)
* [**IDC selects an existing public dataset**](#suggest-an-existing-dataset), which anyone can suggest

```mermaid
flowchart LR
    T(["Through TCIA"]) --> T1("TCIA de-identifies,<br/>curates, publishes")
    D(["Directly to IDC"]) --> D1("Initial email,<br/>first assessment")
    D1 -- if promising --> D2("Detailed description<br/>of the dataset")
    D2 --> D3("IDC review")
    D3 -- if accepted --> D4("Upload, convert,<br/>you review")
    S(["Suggest a dataset"]) -- if selected --> S1("IDC converts,<br/>assigns DOI")
    T1 --> R[("IDC data<br/>release")]
    D4 --> R
    S1 --> R

    classDef tcia fill:#E3EEFA,stroke:#3A7BC8,color:#173A63
    classDef direct fill:#E2F4EA,stroke:#2E9A5D,color:#164A2C
    classDef select fill:#FCEEDD,stroke:#D4832A,color:#5A3610
    classDef idc fill:#2F3E5C,stroke:#8EA4CC,stroke-width:2px,color:#FFFFFF
    class T,T1 tcia
    class D,D1,D2,D3,D4 direct
    class S,S1 select
    class R idc
```

### Through TCIA

[TCIA](https://www.cancerimagingarchive.net/) works with data submitters to de-identify, curate and publish cancer imaging collections, and assigns each one a DOI. IDC is the only place to download the public DICOM collections that TCIA publishes. A collection submitted through TCIA reaches IDC users this way.

New radiology images go through TCIA, because TCIA is currently the only entity IDC recognizes as qualified to de-identify DICOM radiology (see [De-identification](requirements.md#de-identification)). Pathology slides that you cannot de-identify yourself can go through TCIA too. TCIA may publish them in their original format, and IDC can then convert the public release to DICOM.

TCIA also accepts and distributes data that is not in DICOM, which IDC does not host. This includes radiology images that are no longer in DICOM, such as images converted to NIfTI or NRRD, which IDC cannot take (see [DICOM format](requirements.md#dicom-format)). Contact TCIA directly for its submission process.

TCIA is one route, not the only one. If you have annotations or analysis results for images already in IDC, contribute them [directly to IDC](#directly-to-idc) instead.

### Directly to IDC

You can contribute two kinds of data directly:

* **Original collections**, meaning images that are not yet in IDC. Today these are mostly digital pathology slides that are already de-identified, or that you can de-identify yourself; new radiology goes [through TCIA](#through-tcia). Clinical data that accompanies the images can be contributed with them (see [Clinical data](contribution-process.md#clinical-data)). IDC prioritizes NCI-funded driving projects and selected initiatives. Other strong datasets can be proposed and are reviewed case by case, without a guarantee of acceptance.
* **Derived data for images already in IDC**: expert annotations, segmentations and other results produced by ML models, radiomics features, quality labels and similar. Anyone may apply. Acceptance depends on the value of the contribution. IDC's capacity limits how many contributions it can take on and when.

{% hint style="info" %}
If you have annotations or analysis results for images already in IDC, please contribute them directly to IDC rather than through TCIA. This makes the process simpler and the conversion to DICOM more straightforward, and your results are likely to be available in IDC sooner.
{% endhint %}

Contributing directly takes several steps. A short first email is enough to start. If IDC finds the proposal promising, you then describe the dataset in detail, and IDC decides whether to accept it based on that description. Only an accepted contribution moves on to upload, conversion to DICOM and your review of the result.

See [Requirements](requirements.md) for what IDC requires, and [Contribution process](contribution-process.md) for the steps.

### Suggest an existing dataset

IDC does not just wait for submissions. It also identifies existing public datasets and converts them to DICOM itself, choosing them for their value and other factors. You can suggest a dataset for IDC to consider, whether you authored it or not, by emailing [support+submissions@canceridc.dev](mailto:support+submissions@canceridc.dev).

Only datasets with a permissive license and evidence of value are considered. IDC decides which suggestions to take on.

When IDC converts a published dataset, the Zenodo record for the DICOM version always cites and acknowledges the source. When the source has a DOI, the record's metadata links to it as the dataset the DICOM version is derived from.

When IDC selects a dataset, it tries to reach the original authors. It invites them to take part in the conversion and to review the results. Authors who contribute are invited to be listed as co-authors of the Zenodo record for the DICOM version. IDC cannot list anyone as a co-author without their contribution and consent.

## Examples

| Route | Dataset | What happened |
| --- | --- | --- |
| Through TCIA | MRI-DIR ([10.7937/K9/TCIA.2018.3f08iejt](https://doi.org/10.7937/K9/TCIA.2018.3f08iejt)) | MR and CT images of a porcine phantom and of synthetic head and neck subjects, built at MD Anderson to measure the accuracy of deformable image registration, and published by TCIA. IDC distributes the DICOM images; the deformation vector fields, a MATLAB package, remain on TCIA. |
| Direct: original collection | BoneMarrowWSI-PediatricLeukemia ([10.5281/zenodo.14933087](https://doi.org/10.5281/zenodo.14933087)) | Bone marrow aspirate smear slides with expert annotations and clinical data for 246 pediatric leukemia cases. Converted to DICOM SM and ANN by IDC. |
| Direct: derived data | RMS-Mutation-Prediction-Expert-Annotations ([10.5281/zenodo.10462857](https://doi.org/10.5281/zenodo.10462857)) | Expert annotations of the slides in the RMS-Mutation-Prediction collection already in IDC. Converted to DICOM by IDC. |
| Selected by IDC | RCC-AID ([10.5281/zenodo.22284133](https://doi.org/10.5281/zenodo.22284133)) | Kidney, tumor and cyst annotations of TCGA CT scans, published in NIfTI under CC BY 4.0 ([10.5281/zenodo.20719257](https://doi.org/10.5281/zenodo.20719257)). IDC selected the dataset and converted it to DICOM SEG. |
| Selected by IDC | Pan-Cancer-Nuclei-Seg-DICOM ([10.5281/zenodo.11099004](https://doi.org/10.5281/zenodo.11099004)) | Nuclei segmentations of TCGA slides, distributed by TCIA in non-DICOM form ([10.7937/TCIA.2019.4A4DKP9U](https://doi.org/10.7937/TCIA.2019.4A4DKP9U)). IDC prioritized the dataset and converted it to DICOM SEG and ANN. |

## Questions

Email [support+submissions@canceridc.dev](mailto:support+submissions@canceridc.dev) about contributing data. For other questions about IDC, post on the [IDC User Forum](https://discourse.canceridc.dev/).
