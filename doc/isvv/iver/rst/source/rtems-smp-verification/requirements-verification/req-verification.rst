.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _req-ver-section:


Requirements Verification
=========================

RTEMS SMP being a generic Real-Time Operating System (RTOS), meant to be reused by several types of applications, does not have,
by itself, a System Software Specification (SSS). Rather than driven by baseline requirements, it has been constructed on the
bases of the need to provide an Application Program Interface (API) and implement the essential features of a RTOS, all managed
by the RTEMS community through its ticket and repository platform.

Still, within the scope of RTEMS SMP qualification, software requirements were specified and traced (to design, implementation and tests).
Those are the requirements that have been checked within the scope of this verification. Upper traceability was not checked, as the System
Software Specification (SSS) will be specific to each mission / application reusing / integrating the RTEMS. Only upon each RTEMS integration
and during its reuse analysis, the (mission specific) SSS requirements will then be confronted and traced to RTEMS software requirements,
as to grant that RTEMS fits the mission purpose and to identify any adaptation / customisation need. The ISVV specific to the mission,
on which RTEMS is reused, shall then just focus on the independent verification of the Software Reuse File (SRF) and the traceability with RTEMS software requirements.


Given this context, the specific applicable ISVV tasks and goals for this RTEMS requirements verification has been as expressed within :numref:`isvv-tasks-req-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.16\textwidth}
                    |>{\centering\arraybackslash}m{0.16\textwidth}
                    |m{0.59\textwidth}|

.. _isvv-tasks-req-table:

.. table::  ISVV tasks / goals for the RTEMS requirements verification
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------+
  |Sub-scope                        |ISVV Guide :ref:`[RD-3]<[RD-3]>` |Main Goal                        |
  |                                 |Ref.                             |                                 |
  +=================================+=================================+=================================+
  |Technical Specification          |IVE.TA.T1.S3                     |Verify software requirements     |
  |Verification                     |                                 |correctness.                     |
  |                                 +---------------------------------+---------------------------------+
  |                                 |IVE.TA.T1.S4                     |Verify the consistent            |
  |                                 |                                 |documentation of the software    |
  |                                 |                                 |requirements.                    |
  |                                 +---------------------------------+---------------------------------+
  |                                 |IVE.TA.T1.S5                     |Verify software requirements     |
  |                                 |                                 |completeness.                    |
  |                                 +---------------------------------+---------------------------------+
  |                                 |IVE.TA.T1.S7                     |Verify the readability of the    |
  |                                 |                                 |software requirements.           |
  |                                 +---------------------------------+---------------------------------+
  |                                 |IVE.TA.T1.S8                     |Verify the timing and sizing     |
  |                                 |                                 |budgets of the software          |
  |                                 |                                 |requirements.                    |
  |                                 +---------------------------------+---------------------------------+
  |                                 |IVE.TA.T1.S10                    |Verify that the software         |
  |                                 |                                 |requirements are testable.       |
  +---------------------------------+---------------------------------+---------------------------------+


The Software Requirements Specification (SRS) of each default Qualification Data Package (QDP), i.e., for GR712RC and GR740 boards in both
Uni-core and Symmetric Multiprocessing (SMP) configurations, have been analysed, namely :ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`, :ref:`[AD-4]<[AD-4]>` and :ref:`[AD-5]<[AD-5]>`.
The respective Interface Control Documents (ICDs), were also checked, namely :ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`, :ref:`[AD-12]<[AD-12]>` and :ref:`[AD-13]<[AD-13]>`.

Moreover, the QDP release inspected during this activity has been the QDP release 2
(related findings highlight that those were initially reported on that earlier version) and then one has completed the analysis
with QDP release 3, both as provided in ESA dedicated `RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_.
There one can also refer to these QDP's Software Configuration File (SCF) / Software User Manual (SUM) for further configuration details.

A summary of the ISVV findings reported within the scope of requirements verification is provided in :numref:`isvv-findings-req-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.21\textwidth}
                    |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. _isvv-findings-req-table:

.. table::  ISVV findings’ summary (regarding requirements)
  :class: longtable

  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |Finding Number                          |Finding Title       |Documents                                         |Classification      |Problem Type        |
  +========================================+====================+==================================================+====================+====================+
  |RTEMS-SMP-REQ-VER-001                   |SRS typos and small |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Comment             |Readability and     |
  |                                        |mistakes            |(of QDP Rel. 2)                                   |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-002                   |Contradictory       |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Minor               |Internal consistency|
  |                                        |constraints         |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-003                   |Time margins        |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Minor               |Correctness         |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |                    |
  |                                        |                    |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |                    |                    |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-004                   |Incomplete          |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Correctness         |
  |                                        |requirements        |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-005                   |"Will" verb within  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Minor               |Correctness         |
  |                                        |requirements        |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    | 
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-006                   |Confusing wording   |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Comment             |Readability and     |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-007                   |Unclear connections |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Minor               |Readability and     |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-008                   |Undefined behaviour |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Correctness         |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |                    |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |                    |                    |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-009                   |Too many dependent  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-4]<[AD-4]>`,     |Minor               |Internal consistency|
  |                                        |requirements        |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-010                   |No requirements     |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Completeness        |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`,     |                    |                    |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-011                   |Differing wording   |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Comment             |External consistency|
  |                                        |between GR740 and   |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`,     |                    |                    |
  |                                        |GR712RC             |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-012                   |Typos/small         |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Comment             |Readability and     |
  |                                        |mistakes            |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-013                   |Formatting of       |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Comment             |Readability and     |
  |                                        |parameters and      |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  |                                        |directives          |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-014                   |Missing references  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Readability and     |
  |                                        |in bibliography     |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  |                                        |and links           |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-015                   |Incorrect verb for  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Correctness         |
  |                                        |a requirement       |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |                    |[RD-05]                                           |                    |                    |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-016                   |Directive not       |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Completeness        |
  |                                        |specified           |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |                    |(of QDP Rel. 2)                                   |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-017                   |Inconsistent dates  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Internal consistency|
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |                    |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-018                   |Items out of the    |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`, |Comment             |Readability and     |
  |                                        |pre-qualified set   |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-019                   |Repeated description|:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Internal consistency|
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-020                   |Colliding           |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Internal consistency|
  |                                        |descriptions        |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-021                   |Bibliography        |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Readability and     |
  |                                        |references          |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-022                   |Performance limits  |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Completeness        |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-023                   |Inconsistency       |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Internal consistency|
  |                                        |between requirements|:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |sections            |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-024                   |References to       |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |Correctness         |
  |                                        |incorrect board     |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-025                   |ICD references      |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-026                   |Constraints sections|:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Minor               |External consistency|
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-027                   |Missing             |--                                                |Minor               |Completeness        |
  |                                        |presentations       |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-028                   |HW documentation    |--                                                |Comment             |Completeness        |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-029                   |Too many conditions/|:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Readability and     |
  |                                        |very complex        |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  |                                        |requirement         |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-030                   |ICD typos/small     |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Comment             |Readability and     |
  |                                        |mistakes            |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-031                   |Merge requirements  |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Comment             |Internal consistency|
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-032                   |Incorrect definition|:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Correctness         |
  |                                        |of inner elements of|:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  |                                        |structs             |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-033                   |Same error codes for|:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Comment             |Internal consistency|
  |                                        |different conditions|:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-034                   |Duplicated line     |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-035                   |ICD undefined       |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Comment             |Completeness        |
  |                                        |acronyms            |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-036                   |Undescribed         |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Readability and     |
  |                                        |interface enumerator|:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  |                                        |definitions         |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-037                   |Missing interfaces  |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Major               |Completeness        |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-038                   |Unspecified         |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Completeness        |
  |                                        |interface-types     |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-039                   |Sentence            |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Readability and     |
  |                                        |construction        |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |maintainability     |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-040                   |ICD is very tied to |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |Minor               |Technical           |
  |                                        |a specific C        |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |feasibility         |
  |                                        |compiler            |                                                  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-041                   |Units for data      |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Completeness        |
  |                                        |representing a      |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |physical quantity   |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |                    |                    |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-042                   |Memory budgets      |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Major               |Completeness        |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |                    |
  |                                        |                    |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |                    |                    |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-REQ-VER-043                   |Indexed bookmarks   |:ref:`[AD-2]<[AD-2]>`, :ref:`[AD-3]<[AD-3]>`,     |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-4]<[AD-4]>`, :ref:`[AD-5]<[AD-5]>`      |                    |maintainability     |
  |                                        |                    |:ref:`[AD-6]<[AD-6]>`, :ref:`[AD-7]<[AD-7]>`      |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`, :ref:`[AD-9]<[AD-9]>`      |                    |                    |
  |                                        |                    |:ref:`[AD-10]<[AD-10]>`, :ref:`[AD-11]<[AD-11]>`  |                    |                    |
  |                                        |                    |:ref:`[AD-12]<[AD-12]>`, :ref:`[AD-13]<[AD-13]>`  |                    |                    |
  +----------------------------------------+--------------------+--------------------------------------------------+--------------------+--------------------+



As it can be seen in the following tables and charts, most of the findings were minor issues.
Regarding their type, readability and maintainability has been the most predominant issue type followed by completeness along with internal consistency:


.. tabularcolumns |>{\centering\arraybackslash}m{0.3\textwidth}|m{0.3\textwidth}|m{0.3\textwidth}|

.. _findings-severity-req-table:

.. table:: Findings’ severity (regarding requirements)
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------+
  |Severity                         |Count                            |Percentage                       |
  +=================================+=================================+=================================+
  |Comment                          |13                               |30,23%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Minor                            |22                               |51,16%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Major                            |8                                |18,60%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |**Total**                        |**43**                           |**100%**                         |
  +---------------------------------+---------------------------------+---------------------------------+




.. tabularcolumns |>{\centering\arraybackslash}m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|

.. _findings-type-req-table:

.. table:: Findings’ type (regarding requirements)
  :class: longtable

  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Type                     |ID                       |Count                    |Percentage               |
  +=========================+=========================+=========================+=========================+
  |External Consistency     |EC                       |2                        |4,65%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Internal Consistency     |IC                       |8                        |18,60%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Correctness              |CR                       |7                        |16,28%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Technical Feasibility    |TF                       |1                        |2,33%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Readability and          |R&M                      |15                       |34,88%                   |
  |Maintainability          |                         |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Completeness             |CP                       |10                       |23,26%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |**Total**                |                         |**43**                   |**100%**                 |
  +-------------------------+-------------------------+-------------------------+-------------------------+



.. _rids-per-severity-figure:

.. figure:: ../figures/reqs-severity-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ severity distribution (regarding requirements)



.. _rids-per-type-figure:

.. figure:: ../figures/reqs-type-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ type distribution (regarding requirements)



For further details on each ISVV finding regarding requirements verification, please refer to :ref:`Annex B.1<annex_b1>`.


.. toctree::
   :maxdepth: 4
   :caption: Contents

   req-ver-recommendation


