# Requirements

{% hint style="info" %}
**Not sure how your data can come into IDC?** The [IDC submission helper](https://imagingdatacommons.github.io/submission-helper/) asks up to four questions, names the route that fits your data, and drafts your first email to IDC.
{% endhint %}

IDC stakeholders decide which contributions are accepted. They are the IDC team leads, project managers and federal leads. Every contribution is reviewed individually, and acceptance is not guaranteed.

## Public access and license

IDC only hosts public data. Your data must be available to anyone without a data use or data transfer agreement.

IDC does not support restricted access or embargoes. Data in IDC is open to everyone from the day it is released.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) is strongly preferred. Non-commercial licenses are strongly discouraged and are considered only under exceptional circumstances. See [Licensing and attribution](../data/licensing.md) for how licenses apply to IDC data.

Why CC BY:

* **It lets everyone use the data.** IDC's goal is to accelerate scientific discovery and the search for cancer cures. Academic and commercial researchers both do that work, and a non-commercial (NC) license excludes the commercial ones.
* **NC licenses leave model training in doubt.** It is not settled whether a model trained on NC data is itself bound by the NC clause. There is no established precedent, and it has been argued that trained model weights may be considered a derivative work of the training data ([Franceschelli et al., 2024](https://doi.org/10.48550/arXiv.2407.13493)).

### Data that must wait for a paper

If you plan a paper about the dataset, we strongly encourage you to post a preprint, which the dataset's record can reference. If the data can be public once the preprint is out, IDC can go ahead then.

If the data must wait for the paper itself:

* deposit it on [Zenodo](https://zenodo.org/), under embargo or with access restricted to the journal's reviewers, organized as IDC advises so that it can be accepted as is
* IDC ingests the data once the Zenodo record is public and a preprint or the paper describes the dataset
* until the record is public, IDC can answer questions and check a sample of the data; the full review starts once the data is public

## Description of the dataset

IDC strongly prefers contributions that come with a document describing how the dataset was created, such as a published paper, a preprint or a technical report. If a paper is planned, we strongly encourage you to post a preprint.

## Evidence of value

Tell IDC why the data is worth hosting. Examples:

* the data was collected under a competitive research grant
* the data is described in a peer-reviewed publication
* for manual annotations: the qualifications of the experts who made them
* for ML results: published or otherwise established performance of the model, and documented quality assurance

## De-identification

{% hint style="warning" %}
IDC does not de-identify data, and does not check the results of de-identification. Making sure the data is de-identified is the submitter's responsibility.
{% endhint %}

You have two options:

* **Use an entity IDC already recognizes as qualified to de-identify your type of data.** IDC has already reviewed how such an entity de-identifies data, so it does not review that again for each dataset.
* **De-identify the data yourself, or use an entity IDC has not reviewed before.** In this case you submit documentation describing how the data was de-identified. IDC reviews the documentation, but not the data, and gives you feedback. Acceptance is not guaranteed.

How closely IDC reviews the documentation depends on the type of data:

* **Digital pathology slides in vendor formats** are easier. IDC converts them to DICOM and controls which metadata is carried over.
* **DICOM radiology** is riskier, because identifying information can remain in many places in the DICOM headers and in the pixel data. TCIA is currently the only entity IDC recognizes as qualified to de-identify DICOM radiology.

If you annotate images that are already in IDC, make sure that annotating and converting them does not add identifying information back. See [Avoid adding identifying information](annotating-images-in-idc.md#avoid-adding-identifying-information).

## DICOM format

All data in IDC is in DICOM. If your data is in another format, IDC considers it only when conversion to DICOM is feasible. IDC then either converts it or guides you through the conversion (see [Preparing data in DICOM](preparing-data-in-dicom.md)).

IDC cannot take new radiology images that are no longer in DICOM, for example images converted to NIfTI, NRRD, PNG or JPEG. The original DICOM metadata was lost in that conversion, and converting the images back to DICOM is difficult. If you still have the original DICOM files, contribute those. [TCIA](https://www.cancerimagingarchive.net/) accepts data that is not in DICOM. This applies to the images themselves: annotations and analysis results for images already in IDC can be converted from formats such as NIfTI.

## Annotations of images in IDC

{% hint style="warning" %}
If you annotate or analyze images that are already in IDC, keep track of exactly which images each annotation or result applies to, using their DICOM UIDs. This is a prerequisite for converting your results to DICOM: without it, IDC cannot link your results to the images they describe.
{% endhint %}

[Annotating images in IDC](annotating-images-in-idc.md) describes how to do this, and other practices that make conversion possible and avoid rework. They are easiest to follow if you plan for them before you start annotating.

Ready to get in touch? See [Contribution process](contribution-process.md).
