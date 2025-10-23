.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _quality-assurance-aspects:

Quality Assurance Aspects
*************************

Working Procedures and Standards
================================

The verification and validation tasks are going to be performed in accordance with the SW requirements
defined ECSS-Q-ST-80C Rev.1 :ref:`[AD-3]<[AD-3]>` and the ECSS–E-ST-40C :ref:`[AD-4]<[AD-4]>`
and based on ESA ISVV Guide :ref:`[AD-2]<[AD-2]>`.

The compliance to the standards will be assured by performing the associated QA activities and with 
the generation of the related evidence and results of the verification and validation activities.

Reviews
=======

A review is an evaluation technique in which software requirements, design, or other products are 
examined by a person or group other than the author to detect faults, violations of development 
standards, and other problems.
As defects are found and fixed the quality of the work product increases.
Peer reviews are a recognized method to achieve this objective.

Two review types will be used in the scope of the project deliverables, Commentary and Walkthrough:

* Commentary means that the review is made individually, and the commentaries are recorded and 
  sent to the author.
* Walkthrough means that the work product is reviewed at a meeting. A walkthrough review begins 
  with the distribution of the item to be reviewed (e.g., a specification, test data) prior to the 
  review meeting. Each participant is required to analyse the item on his own before the meeting occurs.
  During the review, which is the meeting with all the review participants involved, the item is 
  jointly analysed to find as many errors as possible. All errors found are recorded, but no attempt 
  is made to correct the errors at that time. At some point in the future, it must be verified that 
  corrective action was taken over the raised issues.

For every review, a DRR (Document Review Report)/CRR (Code Review Report) is generated. 

DRR/CRR includes a list of problems found during the review along with the identifier, originator, 
description and criticality. DRR/CRR will also include the name of the reviewers and their roles in 
the project. A review is considered complete when all problems found during have been corrected and 
verified.

In each review a person is assigned to verify if the modifications have been implemented and only after
that verification activity is the review considered complete, completing the review procedure.
Errors found during the review can be considered Low (L), Medium (M) and Critical (C).
According to CRITICAL Software's review process Low errors are spelling, formatting or typo errors.
Medium errors are those that refer to sections that although having the correct information,
don’t explain it in the required/ expected manner.
Critical errors are those affecting sections that do not express correct information or errors
that will require major changes in the document.

Project deliverables will be subject, by default, to commentary reviews.
Deliverables that may require further discussion due to their importance and/or require major technical
decisions, etc. may be subject to meeting walkthrough reviews. Both review types will be recorded (i.e., generate review report evidence).

In the scope of actual project ISVV activities, reviews/inspections will also be used as a method to attain some of the ISVV tasks.

Metrics
=======

Within the scope of ISVV it could be useful to collect some metrics (either to better report progress, assert quality or determine causes for blockings/delays) and their applicability will depend on the type of task/phase within the RTEMS SMP ISVV. The following table describes them. Those shall be collected and presented as needed.

.. tabularcolumns:: |m{0.25\textwidth}
                    |m{0.65\textwidth}|

.. _qa-metrics-table:

.. table::  Applicable metrics by IVE activity
  :class: longtable

  +------------------------------------+----------------------------------------------------------------------+
  |Main Activity                       |Metrics                                                               |
  +====================================+======================================================================+
  |Project Management and              |- Number of issues raised.                                            |
  |                                    |- Number of open issues.                                              |
  |Quality Assurance                   |- Created vs resolved timeline chart.                                 |
  |                                    |- Time to first response.                                             |
  +------------------------------------+----------------------------------------------------------------------+
  |SW Technical Specification          |- Percentage of requirements analysed by component.                   |
  |                                    |                                                                      |
  |Analysis                            |                                                                      |
  +------------------------------------+----------------------------------------------------------------------+
  |Design Analysis                     |- Percentage of architectural design elements analysed by component.  |
  +------------------------------------+----------------------------------------------------------------------+
  |Source Code Analysis                |- Percentage of lines of code analysed by component.                  |
  |                                    |- Timing and sizing budgets analysis progress.                        |
  |                                    |- Percentage of integration tests analysed by component.              |
  |                                    |- Percentage of unity tests analysed by component.                    |
  +------------------------------------+----------------------------------------------------------------------+

Verification Activities
=======================

During the project, several verification activities must be carried out, such as:

* Ensure that the outputs defined in the plans are being produced.
* Verify that the followed approach and outputs are as defined in :numref:`ive-plan-overview` and ISVV Guide :ref:`[AD-2]<[AD-2]>`.
* Verify the quality of formal documents delivered, through checklists.
* Ensure the review process, certifying that it is fulfilled as defined in the QAP and through the production of the 
  Document Review Report.
* Participate in the review of the Independent Test Plan and ensure the correct implementation and execution of 
  test procedures.

Software QA Reporting
=====================

QA activities will be reported in the Quality Assurance Report, including metrics report, actions tracking and
verification. The traceability between quality records and inspected products will be controlled through dedicated
fields included in the quality records. The Quality Assurance Report and all the quality records are kept in a 
dedicated folder under configuration management.

Software Quality Assurance Reports will be delivered integrated into monthly reports.
