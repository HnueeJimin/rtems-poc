.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _test_specs:

--------------------------------------
Software Validation Test Specification
--------------------------------------

.. _specs_templ:

Test Case Specification Template
================================

The independent validation test cases will be specified within an excel workbook (refer to :ref:`Annex A<annex-A>`). Later it will also be used to detail each test outcome and validation campaign status.
The following table describe how test specifications will be written and the rational for each filed.

.. tabularcolumns:: |m{0.17\textwidth}
                    |m{0.77\textwidth}|

.. _table-tc-temp:

.. table::  Test case template
  :class: longtable

  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |TEMPLATE FIELD      |DESCRIPTION                                                                                                                                                       |
  +====================+==================================================================================================================================================================+
  |Test case identifier|Specifies the test case uniquely. The format is RTEMS-SMP-IVA-TCS-NN (e.g., RTEMS-SMP-IVA-TCS-01), to indicate:                                                   |
  |                    |                                                                                                                                                                  |
  |                    | - RTEMS SMP.                                                                                                                                                     |
  |                    |                                                                                                                                                                  |
  |                    | - IVA – Independent Validation.                                                                                                                                  |
  |                    |                                                                                                                                                                  |
  |                    | - TCS – Test Case Specification.                                                                                                                                 |
  |                    |                                                                                                                                                                  |
  |                    | - NN - Master test case number (sequential number starting in 01).                                                                                               |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Name                |Test case name.                                                                                                                                                   |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Author              |This field shall provide the name of the author(s) of the test case.                                                                                              |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Test execution      |This field shall describe the entity responsible for executing the test case.                                                                                     |
  |responsible         |                                                                                                                                                                  |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Purpose             |This field shall describe the purpose of the test case.                                                                                                           |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Test case driver(s) |This field shall identify what has been the source / trigger / rational for creating the independent validation test case.                                        |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Related requirements|This field shall identify requirements/document sections relevant for the                                                                                         |
  |\\ sources          |test case.                                                                                                                                                        |
  |of information      |                                                                                                                                                                  |
  |                    |PS: One shall notice that Independent Validation Test Cases are not requirements                                                                                  |
  |                    |oriented. Each SW component individual requirement shall have already been                                                                                        |
  |                    |validated by the previous regular validation campaigns.                                                                                                           |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Test item(s)        |This paragraph shall identify specific issues addressed by the test case.                                                                                         |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Input specifications|Specifies actions and inputs required to execute the test case. Some of the                                                                                       |
  |                    |inputs will be specified by value (with tolerances where appropriate), while                                                                                      |
  |                    |others, such as constants tables or transaction files, will be specified by                                                                                       |
  |                    |name. Identify all appropriate databases, files, terminal messages, memory                                                                                        |
  |                    |resident areas, and values passed by the operation system. Specify all required                                                                                   |
  |                    |relationships between inputs (e.g., timing sequences).                                                                                                            |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Output              |Specify all outputs and behaviour characteristics (e.g., response time) expected                                                                                  |
  |specifications      |for the test items, to consider the test as “passed”. Provide all exact values                                                                                    |
  |                    |(with tolerances where appropriate) for each required output or feature.                                                                                          |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Notes               |Specifies any other relevant information to the test, such as rationale behind                                                                                    |
  |                    |the execution, additional references, etc.                                                                                                                        |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
  |Dependencies        |Lists the identifiers of test cases that must be executed prior to this test                                                                                      |
  |                    |case. Summarizes the nature of the dependencies.                                                                                                                  |
  +--------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+

The Test Case template also presents a set of fields that shall be updated through the test campaign:

.. tabularcolumns:: |m{0.17\textwidth}
                    |m{0.77\textwidth}|

.. table::  Test case template – test data
  :class: longtable

  +--------------------+---------------------------------------------------------------------------------+
  |Template Field      |Description                                                                      |
  +====================+=================================================================================+
  |Test procedure      |The name of the test(s) procedure(s) that implements the test case.              |
  |(script)            |                                                                                 |
  +--------------------+---------------------------------------------------------------------------------+
  |Test log file name  |The name of the test log that contains the results of the test case execution.   |
  +--------------------+---------------------------------------------------------------------------------+
  |SW version          |The version of the SW being tested.                                              |
  +--------------------+---------------------------------------------------------------------------------+
  |Date                |Date of the test execution.                                                      |
  +--------------------+---------------------------------------------------------------------------------+
  |Bench               |Information regarding the test bench.                                            |
  +--------------------+---------------------------------------------------------------------------------+
  |Execution status    |The status of the Test Case execution. Four categories have been defined:        |
  |                    |                                                                                 |
  |                    |- Not Executed – Test Case is yet to be executed.                                |
  |                    |                                                                                 |
  |                    |- Successful – Test Case has been executed and pass/fail criteria is fulfilled.  |
  |                    |                                                                                 |
  |                    |- Failure – Test Case has been executed and pass/fail criteria is not fulfilled. |
  |                    |                                                                                 |
  |                    |- Withdrawn – Test Case has been excluded from the test campaign.                |
  +--------------------+---------------------------------------------------------------------------------+
  |Comments in case of |Comments related to:                                                             |
  |“Failure” or        |                                                                                 |
  |“Withdrawn”         |- The issues found in case of “Failure”.                                         |
  |                    |                                                                                 |
  |                    |- The rationale for excluding the test case from the test campaign.              |
  +--------------------+---------------------------------------------------------------------------------+

.. _tc-summary:

Test Case Specification Summary
===============================

Hereafter is presented a summary of the test cases currently specified for the Independent Validation of the RTEMS SMP. The list with the complete test case
specification details is presented in :ref:`Annex A<annex-A>`.

.. tabularcolumns:: |m{0.47\textwidth}
                    |m{0.47\textwidth}|

.. table::  Summary of the test case specification list
  :class: longtable

  +---------------------+-----------------------------------------------------------------------+
  |Test Case ID         |Test Case Name                                                         |
  +=====================+=======================================================================+
  |RTEMS-SMP-IVA-TCS-01 |Basic SMP                                                              |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-02 |Core Affinity                                                          |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-03 |Semaphores                                                             |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-04 |Messages                                                               |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-05 |Priorities                                                             |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-06 |Rate Monotonic                                                         |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-07 |Timer                                                                  |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-08 |Timer Server                                                           |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-09 |Timer Server - Default Priority                                        |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-10 |Barrier Manager                                                        |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-11 |Protected Objects - MrsP (SMP feature)                                 |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-12 |Protected Objects - OMIP (SMP feature)                                 |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-13 |Protected Objects - Priority Inheritance                               |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-14 |Protected Objects - Immediate Ceiling Priority                         |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-15 |Pre-qualified functions with "undefined behaviour" - Clock Manager     |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-16 |Pre-qualified functions with "undefined behaviour" - Task Manager      |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-17 |Pre-qualified functions with "undefined behaviour" - Barrier Manager   |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-18 |Pre-qualified functions with "undefined behaviour" - Event Manager     |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-19 |Pre-qualified functions with "undefined behaviour" - Message Manager   |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-20 |Pre-qualified functions with "undefined behaviour" - Partition Manager |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-21 |Pre-qualified functions with "undefined behaviour" - Semaphore Manager |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-22 |Pre-qualified functions with "undefined behaviour" - Base Definitions  |
  +---------------------+-----------------------------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-23 |Hardware Specific SMP Configurations                                   |
  +---------------------+-----------------------------------------------------------------------+
