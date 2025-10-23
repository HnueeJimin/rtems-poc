.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _introduction:

------------
Introduction
------------


The European Space Agency (ESA) started in February 2019 a project, to pre-qualify a subset of RTEMS Symmetric Multiprocessing (SMP), called “Qualification of RTEMS Symmetric Multiprocessing (SMP)”. The objective of that project is to provide a Qualification Toolchain (QT) for RTEMS-SMP that can be used by the European space industry to demonstrate compliance to the applicable standards ECSS-E-ST-40C :ref:`[RD-2]<[RD-2]>` and ECSS-Q-ST-80C :ref:`[RD-1]<[RD-1]>`. The output of this QT is an ECSS compliant pre-qualified RTEMS SMP Qualification Data Package (QDP) including documentation and source code.

The selected RTEMS SMP Qualification perimeter was established based on a survey to relevant stakeholders and potential users, and it represents a very small subset of the complete RTEMS SMP. The total code size within this perimeter is estimated around 60k LOC.

By performing the Independent Software Verification and Validation (ISVV) activities, proposed in the Statement of Work (SoW) :ref:`[RD-4]<[RD-4]>`, which define this project scope, the QDP will be pre-qualified according to the target software criticality category B requirements. This will extend its suitability for the vast majority of on-board space projects.

Objective
=========

This document presents the Independent Validation Plan to be used by CRITICAL Software in the scope of the RTEMS SMP Independent Validation.

This Independent Validation Plan covers the following objectives:

    - To detail the activities required to prepare for and conduct the Independent Software Validation of the RTEMS SMP. Rather than covering the requirements, within the Independent Validation, the intention is to clarify doubts raised during Independent Verification reviews and assess additional robustness, stress, and boundary scenarios.

    - To communicate towards validation team members the tasks that they are to perform and the schedule to be followed.

    - To identify the sources of the information used to prepare the plan.

    - To define the test tools and environment needed to conduct the Independent Validation.

    - To identify the first list of test cases to be executed in the Independent Validation activities.

Moreover, on the overall, the Independent Validation of RTEMS SMP software is split into several different sub-scopes, each with a set of sub-goals, as presented in the following table.

.. tabularcolumns:: |m{0.13\textwidth}
                    |m{0.18\textwidth}
                    |m{0.63\textwidth}|

.. table::  Goals for the independent validation of RTEMS SMP
  :class: longtable

  +-------------------+---------------------+------------------------------------------------------------+
  |Responsible Team   |ISVV Guide           |Main Goal                                                   |
  |                   |:ref:`[RD-3]<[RD-3]>`|                                                            |
  |                   |Referece             |                                                            |
  +===================+=====================+============================================================+
  |CRITICAL Software  |IVA.T1.*             |Identification of Test Cases                                |
  |                   +---------------------+------------------------------------------------------------+
  |                   |IVA.T2.*             |Construction of Test Procedures                             |
  |                   +---------------------+------------------------------------------------------------+
  |                   |IVA.T3.*             |Independent Validation                                      |
  |                   +---------------------+------------------------------------------------------------+
  |                   |N/A                  |To execute the Independent Validation tests in GR712RC and  |
  |                   |                     |GR740 boards with the SMP enabled/disabled build            |
  |                   |                     |configurations (four variants)                              |
  |                   +---------------------+------------------------------------------------------------+
  |                   |N/A                  |To create the independent validation tests as an RTEMS Test |
  |                   |                     |Suite using the RTEMS Test Framework (in compliance with    |
  |                   |                     |license constraints and aims of this activity)              |
  |                   +---------------------+------------------------------------------------------------+
  |                   |N/A                  |To generate the outputs Independent Software Validation Plan|
  |                   |                     |and Independent Software Validation Report (including test  |
  |                   |                     |logs) using the QT                                          |
  +-------------------+---------------------+------------------------------------------------------------+
  |AIRBUS             |IVA.T1.*             |Identification of Test Cases                                |
  +-------------------+---------------------+------------------------------------------------------------+

This plan and some of the later referred independent validation test cases specifications are also partially based in a previous report :ref:`[RD-7]<[RD-7]>`,
delivered by Airbus (as a sub-contractor) to Critical Software (CSW), which contained their contribution to the Independent Validation activities after having performed
the verification of the RTEMS Test Suite.

Scope
=====

In the scope of the overall RTEMS SMP ISVV project and its ISVV Plan :ref:`[AD-2]<[AD-2]>`, this activity is executed as part of WP-2400 (detailed within Annex A.2.4 of the mentioned plan).


Audience
========

The intended audience of this document is:

    - ESA and ESA personnel involved in RTEMS SMP ISVV program.

    - The RTEMS SMP ISVV project team (including both Critical Software and Airbus).


Definitions and Acronyms
========================

The definitions and acronyms mentioned in this document, as well for the overall project documentation, are detailed within RTEMS SMP ISVV Glossary and Acronyms :ref:`[AD-1]<[AD-1]>`.


Document Structure
==================

This document has the following structure:

:numref:`introduction` (:ref:`introduction`), introduces this document presenting the project and background, document purpose, applicable and referenced documents as well this overview of document sections.

:numref:`validation_plan` (:ref:`validation_plan`), provides an overview of the scope, organization, responsibilities, schedule, resources, tools, techniques, and methods necessary to perform the validation on the RTEMS SMP.

:numref:`risks_assumptions` (:ref:`risks_assumptions`), presents the risks and assumptions related to the Independent Validation activities.

:numref:`test_specs` (:ref:`test_specs`) provides a summary of the test cases identified at the time of writing of this Test Plan.

:ref:`Annex A<annex-A>` (:ref:`annex-A`) presents the details of all test case specifications defined at the time of writing of this Independent Validation Test Plan.



Applicable Documents
====================

:numref:`table2` presents the list of documents that are applicable to this document. A document is considered applicable if it complements this document. All its content is directly applied as if it was stated as an annex of this document. Where issue is not referred, the latest is implied.

.. tabularcolumns:: |m{0.60\textwidth}
                    |m{0.34\textwidth}|

.. _table2:

.. table::  Applicable documents
  :class: longtable

  +----------------------------------------------------------------------+------------------------------+
  |Applicable document                                                   |Document Number               |
  +======================================================================+==============================+
  |_`[AD-1]` RTEMS SMP ISVV – Glossary and Acronyms                      |CSW-RTEMSISVV-2021-GLS-04956  |
  +----------------------------------------------------------------------+------------------------------+
  |_`[AD-2]` RTEMS SMP ISVV Plan                                         |CSW-RTEMSISVV-2021-PLN-04938  |
  +----------------------------------------------------------------------+------------------------------+


Referenced Documents
====================

:numref:`table3` presents the list of reference documents. A document is considered a reference if it is referred but not applicable to this document. Reference documents are mainly used to provide further reading. Where issue is not referred, the latest is implied.

.. tabularcolumns:: |m{0.69\textwidth}
                    |m{0.25\textwidth}|

.. _table3:

.. table::  Reference documents
  :class: longtable

  +----------------------------------------------------------------------------------------+------------------------------+
  |Reference Document                                                                      |Document Number               |
  +========================================================================================+==============================+
  |_`[RD-1]` Space Product Assurance - Software Product Assurance                          |ECSS-Q-ST-80C Rev.1           |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-2]` Space Engineering - Software Standard                                         |ECSS-E-ST-40C                 |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-3]` ESA Guide for Independent Software Verification & Validation                  |ESA ISVV Guide, issue 2.0     |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-4]` RTEMS SMP ISVV Statement of Work                                              |ESA-TEC-SOW-022307            |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-5]` RTEMS Software Engineering, Release 6.da50685 (24th November 2021)            | \-                           |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-6]` RTEMS SMP - Technical Note Space Profile. Release 4.                          | \-                           |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-7]` RTEMS ISVV - WP-2400: RTEMS SMP ISVV Independent Software Validation Report   |S&P-RP-ADSS-1001253072        |
  +----------------------------------------------------------------------------------------+------------------------------+
  |_`[RD-8]` RTEMS Classic API Guide, Release 6.dde6f60 (9th December 2020)                | \-                           |
  +----------------------------------------------------------------------------------------+------------------------------+
