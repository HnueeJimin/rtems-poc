.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _configuration-management-and-control:

Configuration Management and Control
*************************************

Configuration Management (CM) is an activity that allows the identification of a software product 
throughout the systematic control of its composition and changes to keep the integrity and 
traceability of the product through the project life cycle.

Configuration Management is the discipline that applies technical and administrative control and 
monitoring to:

* Identify the configuration items.
* Control the changes to configuration items and their related documentation.
* Record and report information needed to manage configuration items effectively, including the 
  status of proposed and approved changes.
* Audit the configuration items to verify conformance to specifications, interface control 
  documents, and other contract requirements.

The CM related process procedures for configuration identification, version control, change control, 
and release management will be used in the scope of the project, unless otherwise stated by ESA.

CRITICAL will use the Bitbucket Git (GIT) as the support tool for configuration identification and 
version control purposes. GIT allows baseline identification for control and reporting purposes, 
tagging for review data packaging and release management support among other features.

Documentation Management and Control
====================================

All documents produced in the scope of the project are subject to CRITICAL's Documentation Management
System and will be subject to the Documentation Control.

The documents will be uniquely numbered and controlled through the version control system according 
to their document classification. A Document Status List will be created, listing all documents 
produced or to be produced by CRITICAL within the scope of the project.

All documents will be produced using Microsoft Word and written in English. These will be provided 
in the original electronic format or in a searchable PDF (Portable Document Format).

As soon as new data package is available a project engineer shall then:

#. ) Download and check the data package integrity and completeness.
#. ) Place it within applicable-documents repository folder, with log message being the notification e-mail.
#. ) Notify all team of the availability of new data (through project mail list).

Test data shall be handled as a configuration item, in accordance with the Configuration Management 
procedures.

Moreover, as soon as deliverables are ready for submission and reviewed, internal delivery checklist 
shall be filled and item placed in dedicated data package folder of repository within deliverables 
path. When all items of a given release are finished, release tags can be applied, data packages can 
be uploaded and notification e-mail can be sent to ESA.

Configuration Status Accounting
===============================

As per the ECSS-M-ST-40C :ref:`[AD-5]<[AD-5]>`, configuration status accounting consists of the formalised recording
and reporting of product characteristics and configuration information, the status of applicable 
changes and departures and the status of their implementation.

To comply with the ECSS-M-ST-40C :ref:`[AD-5]<[AD-5]>` requirements, the following provisions shall be applied to 
individual CIs throughout the whole development process:

* Document changes shall be recorded in the document revision history table.
* Releases and baselines of documents and source code shall be clearly identified in the document 
  revision history.
* Document changes arising from milestone reviews shall be described in detail in the document 
  change traceability table.
* Changes to source code files shall be recorded in Git repository change log.
* If a change arises from a Review Item Discrepancy (RID), the RID number shall be identified in 
  the document change traceability table or source file Git repository change log.
* Changes resulting from change procedures (i.e., SPR/NCR, CR, RFD/RFW and Alerts) shall be 
  recorded in the document and/or source file and shall include the change identification (e.g., the 
  SPR number).

**Note 1:** Changes due to milestone review RIDs shall not be reported in the CIs. The CI shall report 
changes to baseline CIs and changes to the contractual baseline.

Configuration Verification
==========================

The RTEMS SMP ISVV Software Product Assurance (SPA) Engineer will be responsible for performing 
configuration verification activities and report the verification results in the PA section of the 
progress report and/or in the milestone’s product assurance report.

The following activities are performed in the scope of the configuration verification:

* Support requests for audit and certification of software systems by either the organization 
  (e.g., SPAE, Quality Department) or by an external auditor (e.g., as per client request).
* Perform configuration check-ups.
* Perform reviews of CM activities and products.
* Review and update CM documentation as required to ensure that current applicability is maintained.

Audits of CM System
===================

Configuration check-ups validate that the work products conform to approved requirements defined in 
specifications and drawings and that the changes to the initially approved specifications and 
drawings have been incorporated.

The configuration and maintenance of the SCM tools is performed at an organizational level to ensure 
the security and integrity of the data as well as an adequate performance.

Security Management
===================

All Critical Software personal is committed and will follow the company’s Information Security 
Policy - Acceptable Use of Information and Systems Policy of Critical Software.
