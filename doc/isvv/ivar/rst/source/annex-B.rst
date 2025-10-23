.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _annex-B:

Test Case Procedure and Execution Files
=======================================

The test procedures are included alongside the report as a “zip” file named
CSW-RTEMSISVV-2022-TSP-05453_1-rtems-smp-isvv-iva-test-procedures.zip and having the following structure:

.. tabularcolumns:: |m{0.47\textwidth}
                    |m{0.47\textwidth}|

.. _table-pocedures-zip:

.. table::  Attached zip structure for test case procedures
  :class: longtable

  +--------------------------------------------------+--------------------------------------------------+
  |Item                                              |Description                                       |
  +==================================================+==================================================+
  |README.txt                                        |An helper file for one intenting to make use of   |
  |                                                  |the IVA procedures.                               |
  +--------------------------------------------------+--------------------------------------------------+
  |RTEMS-SMP-IVA-TCS-<01-23>.sh                      |An individial execution and analysis script for   |
  |                                                  |each IVA test.                                    |
  +--------------------------------------------------+--------------------------------------------------+
  |run_tests.sh                                      |A script to execute and analyse all test campaign.|
  +--------------------------------------------------+--------------------------------------------------+
  |sparc-gr740-qual-only.ini                         |A ini file for waf build method configuration.    |
  +--------------------------------------------------+--------------------------------------------------+
  |wafbuild.patch                                    |A patch to apply to rtems repo for waf build.     |
  +--------------------------------------------------+--------------------------------------------------+
  |00_uni_test_reference                             |A folder containing reference tests used for      |
  |                                                  |assertions on test cases.                         |
  +--------------------------------------------------+--------------------------------------------------+
  |<01-22_<test-case-name>                           |A folder for each Test Case, having inside the .c |
  |                                                  |source of the test and its makefile.              |
  +--------------------------------------------------+--------------------------------------------------+
  |23.<1-12>_<step-name>                             |A folder for each step of case 23, having inside  |
  |                                                  |the .c source of the test and its makefile.       |
  |                                                  |This test has been split by steps given its       |
  |                                                  |complexity.                                       |
  +--------------------------------------------------+--------------------------------------------------+
  |shared                                            |A folder containing utils and auxiliary functions.|
  +--------------------------------------------------+--------------------------------------------------+

The test execution files/results have been placed alongside the report as a “zip” file named
CSW-RTEMSISVV-2021-RPT-04962_4-rtems-smp-isvv-iva-report-execution-logs-annex.zip.
Within it one can find 4 folders (one for each target combination, namely, 01-gr740-board, 02-gr712rc-board, 03-gr740-sis, and 04-gr712rc-sis)
and each having the following structure:

.. tabularcolumns:: |m{0.47\textwidth}
                    |m{0.47\textwidth}|

.. _table-logs-zip:

.. table::  Attached zip structure for execution files
  :class: longtable

  +--------------------------------------------------+--------------------------------------------------+
  |Item                                              |Description                                       |
  +==================================================+==================================================+
  |01-binaries                                       |A folder having the executable for each test case.|
  +--------------------------------------------------+--------------------------------------------------+
  |02-logs                                           |A folder having a execution log for each test case|
  |                                                  |execution and a single results.txt with the       |
  |                                                  |pass/fail checks and status for the full campaign.|
  +--------------------------------------------------+--------------------------------------------------+
