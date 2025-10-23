.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _introduction:

------------
Introduction
------------

The European Space Agency (ESA) started in February 2019 a project, to pre-qualify a subset of RTEMS Symmetric Multiprocessing (SMP),
called “Qualification of RTEMS Symmetric Multiprocessing (SMP)”.
The objective of that project is to provide a Qualification Toolchain (QT) for RTEMS-SMP that can be used by the European space industry
to demonstrate compliance to the applicable standards ECSS-E-ST-40C :ref:`[RD-2]<[RD-2]>` and ECSS-Q-ST-80C :ref:`[RD-1]<[RD-1]>`.
The output of this QT is an ECSS compliant pre-qualified RTEMS SMP Qualification Data Package (QDP) including
documentation and source code.
The selected RTEMS SMP Qualification perimeter was established based on a survey to relevant stakeholders and
potential users and it represents a very small subset of the complete RTEMS SMP. 
The total code size within this perimeter is estimated around 60k LOC.

By performing the Independent Software Verification and Validation (ISVV) activities, proposed in the Statement of Work (SoW) :ref:`[RD-4]<[RD-4]>`,
which define this project scope, the QDP will be pre-qualified according to the target software criticality category B requirements.
This will extend its suitability for the vast majority of on-board space projects.


Objective
=========

The purpose of this document is to describe the execution of Independent Verification (IVE) of the RTEMS SMP software and report the findings
that have been identified during this ISVV activity.

The independent verification of RTEMS SMP software is split into several different sub-scopes, each with a set of sub-goals,
as presented in the following table.

.. tabularcolumns:: |>{\centering\arraybackslash}m{0.16\textwidth}
                    |>{\centering\arraybackslash}m{0.16\textwidth}
                    |m{0.59\textwidth}|

.. _subscopes-independent-verification-table:

.. table:: Sub-scopes and goals for the independent verification of RTEMS SMP SW
    :class: longtable

    +-------------------------+-------------------------+-------------------------+
    |Sub-scope                |ISVV Guide [RD-3] Ref.   |Main Goal                |
    +=========================+=========================+=========================+
    |Technical Specification  |IVE.TA.T1.S3             |Verify software          |
    |Verification             |                         |requirements correctness |
    |                         +-------------------------+-------------------------+
    |                         |IVE.TA.T1.S4             |Verify the consistent    |
    |                         |                         |documentation of the     |
    |                         |                         |software requirements    |
    |                         +-------------------------+-------------------------+
    |                         |IVE.TA.T1.S5             |Verify software          |
    |                         |                         |requirements completeness|
    |                         +-------------------------+-------------------------+
    |                         |IVE.TA.T1.S7             |Verify the readability of|
    |                         |                         |the software requirements|
    |                         +-------------------------+-------------------------+
    |                         |IVE.TA.T1.S8             |Verify the timing and    |
    |                         |                         |sizing budgets of the    |
    |                         |                         |software requirements    |
    |                         +-------------------------+-------------------------+
    |                         |IVE.TA.T1.S10            |Verify that the software |
    |                         |                         |requirements are testable|
    +-------------------------+-------------------------+-------------------------+
    |Design Analysis          |IVE.DA.T1.S1             |Verify the SW            |
    |                         |                         |architectural design     |
    |                         |                         |external consistency with|
    |                         |                         |the TS                   |
    |                         +-------------------------+-------------------------+
    |                         |IVE.DA.T1.S7             |Verify the readability of|
    |                         |                         |the architectural design |
    |                         +-------------------------+-------------------------+
    |                         |IVE.DA.T3.S5             |Software User Manual     |
    |                         |                         |Verification             |
    +-------------------------+-------------------------+-------------------------+
    |Source Code Analysis     |IVE.CA.T1.S5             |Verify source code       |
    |                         |                         |correctness with respect |
    |                         |                         |to technical             |
    |                         |                         |specification,           |
    |                         |                         |architectural design and |
    |                         |                         |detailed design          |
    |                         +-------------------------+-------------------------+
    |                         |IVE.CA.T1.S6             |Verify the source code   |
    |                         |                         |readability,             |
    |                         |                         |maintainability and      |
    |                         |                         |conformance with the     |
    |                         |                         |applicable standards     |
    |                         +-------------------------+-------------------------+
    |                         |IVE.CA.T1.S7             |Verify the dependability |
    |                         |                         |& safety of the source   |
    |                         |                         |code                     |
    +-------------------------+-------------------------+-------------------------+
    |Formal Methods           |N/A                      |Continue the work        |
    |                         |                         |performed by the QDP     |
    |                         |                         |project team by analysing|
    |                         |                         |the formal methods       |
    |                         |                         |deliverables produced    |
    |                         |                         |(i.e., FV1-200-VS,       |
    |                         |                         |FV2-201-VS and           |
    |                         |                         |FV3-202-VS)              |
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |From FV3-202-VS, perform |
    |                         |                         |the identified           |
    |                         |                         |improvement(s),          |
    |                         |                         |considering its relevance|
    |                         |                         |and the effort involved, |
    |                         |                         |with ESA's agreement     |
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |Minor updates to         |
    |                         |                         |FV1-200-VS, FV2-201-VS   |
    |                         |                         |and FV3-202-VS and       |
    |                         |                         |associated QDP artifacts |
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |Publication of the formal|
    |                         |                         |verification findings in |
    |                         |                         |the RTEMS community      |
    +-------------------------+-------------------------+-------------------------+
    |Doc integration in QT/QDP|N/A                      |Update Qualification     |
    |                         |                         |Toolchain(QT) to generate|
    |                         |                         |this document as part of |
    |                         |                         |QDP                      |
    +-------------------------+-------------------------+-------------------------+




Scope
=====

In the scope of the overall RTEMS SMP ISVV project and its ISVV Plan :ref:`[AD-18]<[AD-18]>`, this activity is executed as part of
WP-2300 (detailed within Annex A.2.3 of the mentioned plan).


Audience
========

This document is addressed to ESA and its European space domain partners following the Independent Verification 
and Validation (ISVV) activities for the RTEMS SMP.

Definitions and Acronyms
========================

The definitions, acronyms and abbreviations mentioned in this document, as well for the overall project documentation,
are detailed within RTEMS SMP ISVV Glossary and Acronyms :ref:`[AD-1]<[AD-1]>`.



Document Structure
==================

This section (:ref:`introduction`) presents this document including the list of applicable and referenced documents.

:numref:`rtems-smp-verif-chap` (:ref:`rtems-smp-verif-chap`) presents the findings of the independent verification of RTEMS SMP software.
Sub-sections exist regarding the several types of verifications, namely, requirements, architecture and design, 
source code and formal methods verification.

:numref:`metrics-and-status` (:ref:`metrics-and-status`) provides the aggregated metrics for the overall ISVV activity,
and the overall ISVV Findings' statuses upon the conclusion of the ISVV project.

:ref:`Annex A<applicable-isvv-guide-checklists-annex>` (:ref:`applicable-isvv-guide-checklists-annex`) presents the applicable ISVV Guide :ref:`[RD-3]<[RD-3]>`
checklists for the RTEMS SMP verification, filled upon competition of related sub-tasks.

:ref:`Annex B<list-of-isvv-findings>` (:ref:`list-of-isvv-findings`) summarises the ISVV findings reported within the scope of this independent verification of RTEMS SMP software.


.. _app-docs:

Applicable Documents
====================

The following table presents the list of the documents that are applicable to this document. A document is considered applicable if it complements this document.
All its content is directly applied as if it was stated as an annex of this document.

.. tabularcolumns:: |m{0.60\textwidth}
                  |m{0.35\textwidth}|

.. _applicable-documents-table:

.. table:: Applicable documents
    :class: longtable

    +--------------------------------------------------+--------------------------------------------------+
    |Applicable Document                               |Document Number                                   |
    +==================================================+==================================================+
    |_`[AD-1]` RTEMS SMP ISVV – Glossary and Acronyms  |CSW-RTEMSISVV-2021-GLS-04956                      |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-2]` RTEMS Qualification Software Requirement| \-                                               |
    |Specification [sparc/gr712rc/smp/3]               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-3]` RTEMS Qualification Software Requirement| \-                                               |
    |Specification [sparc/gr712rc/uni/3]               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-4]` RTEMS Qualification Software Requirement| \-                                               |
    |Specification [sparc/gr740/smp/3]                 |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-5]` RTEMS Qualification Software Requirement| \-                                               |
    |Specification [sparc/gr740/uni/3]                 |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-6]` RTEMS Qualification Data Package        | \-                                               |
    |Software Configuration File [sparc/gr712rc/smp/3] |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-7]` RTEMS Qualification Data Package        | \-                                               |
    |Software Configuration File [sparc/gr712rc/uni/3] |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-8]` RTEMS Qualification Data Package        | \-                                               |
    |Software Configuration File [sparc/gr740/smp/3]   |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-9]` RTEMS Qualification Data Package        | \-                                               |
    |Software Configuration File [sparc/gr740/uni/3]   |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-10]` RTEMS Qualification Interface          | \-                                               |
    |Control Document [sparc/gr712rc/smp/3]            |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-11]` RTEMS Qualification Interface          | \-                                               |
    |Control Document [sparc/gr712rc/uni/3]            |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-12]` RTEMS Qualification Interface          | \-                                               |
    |Control Document [sparc/gr740/smp/3]              |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-13]` RTEMS Qualification Interface          | \-                                               |
    |Control Document [sparc/gr740/uni/3]              |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-14]` RTEMS Qualification Software           | \-                                               |
    |Design Document [sparc/gr712rc/smp/3]             |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-15]` RTEMS Qualification Software           | \-                                               |
    |Design Document [sparc/gr712rc/uni/3]             |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-16]` RTEMS Qualification Software           | \-                                               |
    |Design Document [sparc/gr740/smp/3]               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-17]` RTEMS Qualification Software           | \-                                               |
    |Design Document [sparc/gr740/uni/3]               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-18]` RTEMS SMP ISVV Plan                    |CSW-RTEMSISVV-2021-PLN-04938                      |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-19]` Formal Verification Artifacts          |FV2-201-VS                                        |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[AD-20]` RTEMS SMP ISVV All Findings Except for |CSW-RTEMSISVV-2023-LST-01297                      |
    |Source Code Analysis                              |                                                  |
    +--------------------------------------------------+--------------------------------------------------+




Referenced Documents
====================

The following table presents the list of reference documents. A document is considered a reference document if it is referred but not applicable to this document.


.. tabularcolumns:: |m{0.60\textwidth}
                  |m{0.35\textwidth}|

.. _reference-documents-table:

.. table:: Reference documents
    :class: longtable

    +--------------------------------------------------+--------------------------------------------------+
    |Reference Document                                |Document Number                                   |
    +==================================================+==================================================+
    |_`[RD-1]` Space Product Assurance -               |ECSS-Q-ST-80C Rev.1                               |
    |Software Product Assurance                        |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-2]` Space Engineering -                     |ECSS-E-ST-40C                                     |
    |Software Standard                                 |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-3]` ESA Guide for Independent Software      |ESA ISVV Guide, issue 2.0                         |
    |Verification & Validation                         |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-4]` RTEMS SMP ISVV Statement of Work        |ESA-TEC-SOW-022307                                |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-5]` RTEMS Software Engineering, Release     | \-                                               |
    |6.da50685 (24th November 2021)                    |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-6]` RTEMS SMP ISVV Statement of Work        | \-                                               |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-7]` Technical Note RTEMS SMP Qualification  |QT-109, issue 6                                   |
    |Target                                            |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-8]` RTEMS SMP ISVV WP-2300: Airbus inputs   |S&P-RP-ADSS-1001366787                            |
    |to RTEMS SMP Independent Software Verification    |                                                  |
    |Report                                            |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-9]` Formal Verification Plan                |FV1-200-VS                                        |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-10]` Formal Verification Report             |FV3-202-VS                                        |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-11]` Jerzy Jaśkuć. SPIN/Promela-Based Test  | \-                                               |
    |Generation Framework for RTEMS Barrier Manager.   |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-12]` Eoin Lynch. Using Promela/SPIN to do   | \-                                               |
    |Test Generation for RTEMS-SMP.                    |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-13]` RTEMS SMP Qualification Toolchain (QT) |CSW-RTEMSISVV-2021-RPT-04958                      |
    |Verification Report                               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-14]` RTEMS SMP Qualification Test Suite     |CSW-RTEMSISVV-2021-RPT-04959                      |
    |Verification Report                               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+
    |_`[RD-15]` RTEMS SMP - Technical Note Space       | \-                                               |
    |Profile. Release 4.                               |                                                  |
    +--------------------------------------------------+--------------------------------------------------+