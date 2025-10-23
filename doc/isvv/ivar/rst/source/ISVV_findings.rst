.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _ISVV_findings:

-------------
ISVV Findings
-------------

ISVV Findings Summary
=====================

:numref:`table_findings` presents a summary of the findings that are still applicable to the last executed Independent
Validation (IVA) test campaign.

.. tabularcolumns:: |m{0.21\textwidth}
                    |m{0.40\textwidth}
		    |m{0.14\textwidth}
		    |m{0.14\textwidth}|

.. _table_findings:
		    
.. table::  Summary of the test case findings list
  :class: longtable

  +----------------------+---------------------------------------------------------+---------------+---------------------+
  |Finding ID            |Finding Name                                             |Classification |Finding Type         |
  +======================+=========================================================+===============+=====================+
  |RTEMS-SMP-VAL-01      |"Timer Server" not directly usable.                      |Major          |Completeness         |
  +----------------------+---------------------------------------------------------+---------------+---------------------+
  |RTEMS-SMP-VAL-03 [6]_ |Some functions are listed as unspecified on ICD.         |Major          |External Consistency |
  +----------------------+---------------------------------------------------------+---------------+---------------------+
  |RTEMS-SMP-VAL-05      |Missing NULL pointer check for clock manager directives. |Major          |Correctness          |
  +----------------------+---------------------------------------------------------+---------------+---------------------+

For further details and findings follow-up, one shall refer to the specific "ISVV Findings" worksheet of the workbook
contextualised within :ref:`Annex A<annex-A>`.


.. [6] RTEMS-SMP-VAL-03 is not related with failed tests. This was instead noticed and created at the start of the IVA
   activity, where one was still idealising/drafting topics to be asserted by IVA testing.
