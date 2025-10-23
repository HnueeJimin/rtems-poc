.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _introduction:

Introduction
************

.. header:: This space for rent.

The European Space Agency (ESA) started in February 2019 a project, to pre-qualify a subset of 
RTEMS SMP, called “Qualification of RTEMS Symmetric Multiprocessing (SMP)”.
The objective of that project is to provide a Qualification Toolchain (QT) for RTEMS-SMP that can be used 
by the European space industry to demonstrate compliance to the
applicable standards ECSS-E-ST-40C :ref:`[AD-4]<[AD-4]>` and ECSS-Q-ST-80C :ref:`[AD-3]<[AD-3]>`. The 
output of this QT is an ECSS compliant pre-qualified RTEMS SMP Qualification Data Package (QDP) including
documentation and source code.

The selected RTEMS SMP Qualification perimeter was established based on a survey to relevant stakeholders 
and potential users and it represents a very small subset of the complete RTEMS SMP. 
The total code size within this perimeter is estimated around 60k LOC.

By performing the Independent Software Verification and Validation (ISVV) activities, the QDP will be 
pre-qualified according to the target software criticality category B requirements. This will extend its 
suitability for the vast majority of on-board space projects.


Objective
=========

The purpose of this document is to plan and detail the Independent Verification (IVE) activities for the 
RTEMS SMP.

Scope
=====

ISVV is used to find weaknesses, faults and to raise confidence on the critical parts of the 
Software. The incorporated Real Time Operating System (RTOS) is for sure one of those critical parts. In 
this specific case, the verification activities have two sub-scopes, namely:

* To perform Independent Verification activities on the Qualification Toolchain (QT) and on the RTEMS SMP Test Suite.

* To perform Independent Verification activities on the RTEMS SMP Qualification Data Package (QDP).

Moreover, it is recalled that the Independent Verification of RTEMS SMP software is split into several 
different sub-scopes, each with a set of sub-goals, as presented in the following table.

.. tabularcolumns:: |m{0.13\textwidth}
                    |m{0.17\textwidth}
                    |m{0.62\textwidth}|

.. _subscopes-and-goals-table:

.. table:: Sub-scopes and goals for the independent verification of RTEMS SMP
  :class: longtable

  +----------------+-----------------+------------------------------------------------------------+
  |Sub-Scope       |ISVV Guide Ref.  |Main Goal                                                   |
  +================+=================+============================================================+
  |Simulation of   |Not Applicable   |Verify the generation of the QDP through QT use, namely by: |
  |QT Use          |(N/A)            |                                                            |
  |                |                 |* Installing and performing end-to-end simulations of the   |
  |                |                 |  QT from user point of view.                               |
  |                |                 |* Verification of the correctness of the QDP generated.     |
  +----------------+-----------------+------------------------------------------------------------+
  |Verification of |N/A              |Verify the consistency between the tests defined in the     |
  |the RTEMS SMP   |                 |RTEMS SMP Test Suite and the RTEMS SMP technical            |
  |Test Suite      |                 |specification.                                              |
  |                |                 +------------------------------------------------------------+
  |                |                 |Verify that test specifications and test data are traceable |
  |                |                 |to software requirements.                                   |
  |                |                 +------------------------------------------------------------+
  |                |                 |Verify the test specification correctness and completeness. |
  |                |                 +------------------------------------------------------------+
  |                |                 |Ensure that test specifications are in accordance with the  |
  |                |                 |defined test strategy, namely with respect to the types of  |
  |                |                 |tests to be performed (e.g., functional, boundary,          |
  |                |                 |performance, usability, etc.) and test coverage goals (such |
  |                |                 |as call graph and parameter passing or, for example model   |
  |                |                 |test coverage goals if models are produced by the SW        |
  |                |                 |suppliers).                                                 |
  |                |                 +------------------------------------------------------------+
  |                |                 |Verify if the test specification is defined accordance with |
  |                |                 |the unit and integration test plan, namely in which respect |
  |                |                 |to the types of tests to be performed (e.g., functional,    |
  |                |                 |robustness, performance, usability, etc.) and test coverage |
  |                |                 |goals (such as call graph and parameter passing).           |
  +----------------+-----------------+------------------------------------------------------------+
  |Technical       |IVE.TA.T1.S3     |Verify software requirements correctness.                   |
  |                +-----------------+------------------------------------------------------------+
  |Specification   |IVE.TA.T1.S4     |Verify the consistent documentation of the software         | 
  |                |                 |requirements                                                |
  |Verification    +-----------------+------------------------------------------------------------+
  |                |IVE.TA.T1.S5     |Verify software requirements completeness.                  |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.TA.T1.S7     |Verify the readability of the software requirements.        |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.TA.T1.S8     |Verify the timing and sizing budgets of the software        |
  |                |                 |requirements.                                               |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.TA.T1.S10    |Verify that the software requirements are testable.         |
  +----------------+-----------------+------------------------------------------------------------+
  |Design          |IVE.DA.T1.S1     |Verify the SW architectural design external consistency     |
  |                |                 |with the TS.                                                |
  |Analysis        +-----------------+------------------------------------------------------------+
  |                |IVE.DA.T1.S7     |Verify the readability of the architectural design.         |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.DA.T3.S5     |Software User Manual Verification.                          |
  +----------------+-----------------+------------------------------------------------------------+
  |Source Code     |IVE.CA.T1.S5     |Verify source code correctness with respect to technical    |
  |Analysis        |                 |specification, architectural design and detailed design.    |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.CA.T1.S6     |Verify the source code readability, maintainability and     |
  |                |                 |conformance with the applicable standards.                  |
  |                +-----------------+------------------------------------------------------------+
  |                |IVE.CA.T1.S7     |Verify the dependability & safety of the source code.       |
  +----------------+-----------------+------------------------------------------------------------+
  |Formal          |N/A              |Continue the work performed by the QDP project team by      |
  |                |                 |analysing the formal methods deliverables produced (i.e.,   |
  |Methods         |                 |FV1-200-VS, FV2-201-VS and FV3-202-VS).                     |
  |                |                 +------------------------------------------------------------+
  |                |                 |From FV3-202-VS, perform the identified improvement(s),     |
  |                |                 |considering its relevance and the effort involved, with     |
  |                |                 |ESA’s agreement.                                            |
  |                |                 +------------------------------------------------------------+
  |                |                 |Minor updates to FV1-200-VS, FV2-201-VS and FV3-202-VS and  |
  |                |                 |associated QDP artifacts.                                   |
  |                |                 +------------------------------------------------------------+
  |                |                 |Publication of the formal verification findings in the      |
  |                |                 |RTEMS community.                                            |
  +----------------+-----------------+------------------------------------------------------------+


Audience
========

This document is addressed to RTEMS SMP ISVV team, and as well, to the ESA and ESA European space domain 
partners following the Independent Verification and Validation (ISVV) activities for the RTEMS SMP.

Definitions and Acronyms
========================

The definitions, acronyms and abbreviations mentioned in this document, as well for the overall project 
documentation, are detailed within RTEMS SMP ISVV Glossary and Acronyms :ref:`[AD-1]<[AD-1]>`.



Document Structure
==================

This section (:ref:`introduction`) presents this document including the list of applicable and referenced documents.

:numref:`ive-plan-overview` (:ref:`ive-plan-overview`)  provides a brief summary of the execution approach for the 
Independent Verification tasks.

:numref:`resources-and-infrastructure` (:ref:`resources-and-infrastructure`) details the set of tools to be used in 
the scope of the RTEMS SMP ISVV verification activities.

:numref:`configuration-management-and-control` (:ref:`configuration-management-and-control`) lists configuration 
management aspects to consider during RTEMS SMP ISVV execution.


:numref:`quality-assurance-aspects` (:ref:`quality-assurance-aspects`) lists quality assurance aspects to consider 
during RTEMS SMP ISVV execution.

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
  |_`[AD-2]` ESA Guide for Independent Software      |ESA ISVV Guide, issue 2.0                         |
  |Verification & Validation                         |                                                  |
  +--------------------------------------------------+--------------------------------------------------+
  |_`[AD-3]` Space Product Assurance - Software      |ECSS-Q-ST-80C Rev.1                               |
  |Product Assurance                                 |                                                  |
  +--------------------------------------------------+--------------------------------------------------+
  |_`[AD-4]` Space Engineering - Software Standards  |ECSS-E-ST-40C                                     |
  +--------------------------------------------------+--------------------------------------------------+
  |_`[AD-5]` Space Project Management - Configuration|ECSS-M-ST-40C                                     |
  |and Information Management                        |                                                  |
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
  | \-                                               | \-                                               |
  +--------------------------------------------------+--------------------------------------------------+