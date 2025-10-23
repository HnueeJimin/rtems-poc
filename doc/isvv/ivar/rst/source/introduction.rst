.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _introduction:

------------
Introduction
------------

The European Space Agency (ESA) started in February 2019 a project, to pre-qualify a subset of RTEMS Symmetric Multiprocessing (SMP),
called “Qualification of RTEMS Symmetric Multiprocessing (SMP)”.
The objective of that project was to provide a Qualification Toolchain (QT) for RTEMS-SMP that can be used by the European space industry to
demonstrate compliance with the applicable standards ECSS-E-ST-40C :ref:`[RD-2]<[RD-2]>` and ECSS-Q-ST-80C :ref:`[RD-1]<[RD-1]>`.
The output of this QT has been an ECSS-compliant and pre-qualified RTEMS SMP Qualification Data Package (QDP) including documentation and source code.

The selected RTEMS SMP Qualification perimeter was established based on a survey to relevant stakeholders and potential users,
and it represents a very small subset of the complete RTEMS SMP. The total code size within this perimeter is estimated at around 60k LOC.

By performing the Independent Software Verification and Validation (ISVV) activities, proposed in the Statement of Work (SoW) :ref:`[RD-3]<[RD-3]>`,
which defines this project scope, the QDP will be pre-qualified according to the target software criticality category B requirements. 
This will extend its suitability for the vast majority of on-board space projects.

Objective
=========

The purpose of the Independent Validation Test Report is to present the outcome of the test execution activity as introduced within
Independent Validation Plan :ref:`[AD-3]<[AD-3]>`. It covers the following objectives:

   - List the test scripts used during the test execution.
   - List the version of each configuration item used during the test execution.
   - List the test logs resulting from test execution.
   - List the execution status for each of the 23 tests in the form of PASS/FAIL result.
   - Report of the “failed” results in the format of ISVV Findings.

Scope
=====

In the scope of the overall RTEMS SMP ISVV project and its ISVV Plan :ref:`[AD-2]<[AD-2]>`, this activity is executed as part of WP-2400: IVA of the RTEMS SMP Software.

Audience
========

The intended audience of this document is:

   - ESA personnel involved in RTEMS SMP ISVV program.
   - The RTEMS SMP ISVV project team (including both Critical Software and Airbus).
   - The European space industry making use of the RTEMS SMP Qualification Data Packages.

Definitions and Acronyms
========================

The definitions and acronyms mentioned in this document, as well for the overall project documentation, are detailed within the
RTEMS SMP ISVV Glossary and Acronyms :ref:`[AD-1]<[AD-1]>`.

Document Structure
==================

This document has the following structure:

   - :numref:`introduction` (:ref:`introduction`), introduces this document presenting the project and its background, document purpose, applicable and referenced documents,
     as well this overview of document sections.

   - :numref:`system_overview` (:ref:`system_overview`), presents the list of tools and versions used, as well as the version of the hardware boards
     used during the Test Execution.

   - :numref:`test_results` (:ref:`test_results`) presents results of the independent test execution.

   - :numref:`ISVV_findings` (:ref:`ISVV_findings`), presents a summary of the findings raised during the Independent Test Execution activity.

   - :numref:`Observations` (:ref:`observations`), presents a summary of the observations derived from the Independent Validation Test execution activities.
	
   - :ref:`Annex A<annex-A>` (:ref:`annex-A`), presents the attached workbook holding the Independent Validation Test Cases specification and execution data.

   - :ref:`Annex B<annex-B>` (:ref:`annex-B`), presents the structure of the attached archive holding the Test Cases implementation and execution files.

Applicable Documents
====================

:numref:`table2` presents the list of documents that are applicable to this document. A document is considered applicable if it complements this document.
All its content is directly applied as if it was stated as an annex of this document. Where the issue is not referred to, the latest is implied.

.. tabularcolumns:: |m{0.60\textwidth}
                    |m{0.34\textwidth}|

.. _table2:

.. table:: Applicable documents
   :class: longtable
 
   +-------------------------------------------------------------------+------------------------------+
   |Applicable document                                                |Document Number               |
   +===================================================================+==============================+
   |_`[AD-1]` RTEMS SMP ISVV Glossary and Acronyms                     |CSW-RTEMSISVV-2021-GLS-04956  |
   +-------------------------------------------------------------------+------------------------------+
   |_`[AD-2]` RTEMS SMP ISVV Plan                                      |CSW-RTEMSISVV-2021-PLN-04938  |
   +-------------------------------------------------------------------+------------------------------+
   |_`[AD-3]` RTEMS SMP Independent Validation Plan                    |CSW-RTEMSISVV-2021-SVP-04961  |
   +-------------------------------------------------------------------+------------------------------+


Referenced Documents
====================

:numref:`table3` presents the list of reference documents. A document is considered a reference if it is referred to, but not applicable to this document.
Reference documents are mainly used to provide further reading. Where the issue is not referred to, the latest is implied.

.. tabularcolumns:: |m{0.69\textwidth}
                    |m{0.25\textwidth}|

.. _table3:

.. table:: Reference documents
   :class: longtable
 
   +--------------------------------------------------------------------+------------------------------+
   |Reference Document                                                  |Document Number               |
   +====================================================================+==============================+
   |_`[RD-1]` Space Product Assurance - Software Product Assurance      |ECSS-Q-ST-80C Rev.1           |
   +--------------------------------------------------------------------+------------------------------+
   |_`[RD-2]` Space Engineering - Software Standard                     |ECSS-E-ST-40C                 |
   +--------------------------------------------------------------------+------------------------------+
   |_`[RD-3]` RTEMS SMP ISVV Statement of Work                          |ESA-TEC-SOW-022307            |
   +--------------------------------------------------------------------+------------------------------+
   |_`[RD-4]` RTEMS SMP - Technical Note Space Profile. Release 4.      | \-                           |
   +--------------------------------------------------------------------+------------------------------+

  