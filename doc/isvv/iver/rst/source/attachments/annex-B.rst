.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _list-of-isvv-findings:

*********************
List of ISVV Findings
*********************

The following set of sub-annexes detail the ISVV findings regarding each specific sub-verification scope.


.. _annex_b1:

Findings Regarding Requirements Verification
============================================

The complete findings worksheet is presented in the workbook :ref:`[AD-20]<[AD-20]>` that goes along with this report [20]_.

.. note::
   To see only the findings regarding Requirements Verification one just needs to filter for "Req. Verif." in the first column.



.. _annex_b2:

Findings Regarding Architecture and Design Verification
=======================================================


The complete findings worksheet is presented in the workbook :ref:`[AD-20]<[AD-20]>` that goes along with this report [20]_.

.. note::
   To see only the findings regarding Architecture and Design Verification one just needs to filter for "Design Verif." in the first column.



.. _annex_b3:

Detailed RTEMS SMP Source Code Analysis Data
============================================

The complete findings worksheet is presented in the CSW-RTEMSISVV-2021-RPT-04960_7-rtems-smp-independent-verification-report-code-annex
workbook that goes along with this report. The table below summarizes the detailed information gathered during the RTEMS SMP source code
verification activity and presented in the already mentioned workbook.

.. tabularcolumns:: |>{\centering\arraybackslash}m{0.20\textwidth}
                    |>{\centering\arraybackslash}m{0.18\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. _code-workbook-table:

.. table::  Source code analysis annexed data description
  :class: longtable

  +---------------------------------+-------------------+------------+---------+---------------+
  |Data Designation                 | Supporting Tools                         |Worksheet ID   |
  +                                 +-------------------+------------+---------+               +
  |                                 |Name               |Abbreviation|Version  |               |
  +=================================+===================+============+=========+===============+
  |Workbook presentation            |--                 |--          |--       |Cover          |
  +---------------------------------+-------------------+------------+---------+---------------+
  |  .. _footnote8:                 |--                 |--          |--       |ISVV Findings  |
  |  Raised ISVV Findings [21]_     |                   |            |         |               |
  |                                 |                   |            |         |               |
  +---------------------------------+-------------------+------------+---------+---------------+
  |Summary of the Findings          |--                 |--          |--       |Summary        |
  +---------------------------------+-------------------+------------+---------+---------------+
  |ISVV Findings statistics         |--                 |--          |--       |Statistics     |
  +---------------------------------+-------------------+------------+---------+---------------+
  |Inspected files and their lines  |Count Lines of Code|CLOC        |1.68     |Inspected Files|
  |count                            |                   |            |         |               |
  +---------------------------------+-------------------+------------+---------+---------------+
  |Files and functions complexity   |Unified Code Count |UCC         |2014.08zf|Metrics        |
  +---------------------------------+-------------------+------------+---------+---------------+
  |  .. _footnote9:                 |SonarQube &        |SonarQube & |8.9 LTS &|Checklist      |
  |  Sources compliance with        |CppCheck           |CppCheck    |2.7      |               |
  |  checklist items [22]_          |                   |            |         |               |
  |                                 |                   |            |         |               |
  +---------------------------------+-------------------+------------+---------+---------------+


.. [20] The listed finding references in the excel table are to be considered preceded by the prefix "RTEMS-SMP-".

.. [21] The finding numbers are preceded by the reference "RTEMS-SMP-CODE-VER-".

.. [22] Although some checklist items have been supported by the use of the mentioned tools, most of the checklist items
   were answered based on manual code inspections.