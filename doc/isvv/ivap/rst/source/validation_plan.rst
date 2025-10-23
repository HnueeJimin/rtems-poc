.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _validation_plan:

---------------------------------
Validation Plan
---------------------------------

This chapter provides an overview of the scope, organization, responsibilities, schedule, resources, tools, techniques, and methods necessary to perform the validation.


.. _gen_comments:

General Comments
================

An overall aspect regarding RTEMS, is that it is a reused software in several aspects, namely:

   - In its basis, it has been developed by a community in a generic way, to be used by several types of applications.

   - In its basis, it was not developed taking into consideration the space market:

      - A space profile (refer to :ref:`[RD-6]<[RD-6]>`) had to be applied to it, to filter potentially unsafe and indeterministic features
        (from a mission-critical software point of view, e.g., dynamic memory allocation or the use of external libraries).

      - European Cooperation for Space Standardization (ECSS) standards demanded documentation had to be created/added.

      - As in mission-critical software one shall only include code that is actually needed/used in flight, different versions have to be generated for
        different targets/boards and feature combinations (e.g., Symmetric Multiprocessing or Uni-core):

      - Within the scope of this activity, four default RTEMS Qualification Data Packages (QDP)s are being verified. Those address two different target boards
        over two distinct execution configurations, the Uni-core and Symmetric Multiprocessing (SMP) configurations.

      - These QDPs are derived from the main line of the RTEMS software repository, as part of the RTEMS 6 release.


Validation Scope and Activities
===============================

As mentioned in the RTEMS SMP ISVV Plan :ref:`[AD-2]<[AD-2]>`, the scope of the independent validation plan envelops all the GR712RC and GR740 boards with the SMP enabled/disabled build configurations (four variants), all at a criticality level B. It should be noted that all documentation related with the software items under validation is also applicable for the validation activities (e.g., user manuals).
Within the identified scope, this validation plan will focus on a selected subset of the RTEMS according to a selection process subject to criteria such as criticality, results of prior verification activities, coverage by prior validation activities, robustness issues, RTEMS test suite constraints, etc.

The Independent Validation for the RTEMS SMP includes the following activities:

- **Test Plan and Identification of test cases -** comprises the identification of all the necessary resources and test strategy. The evaluation, selection, specification, and review of the test cases to be executed is also performed in this activity. The outcome of the activity is the Independent Test Plan (this document), containing/referencing all the test cases specification.

- **Construction of Test Procedures –** implementation of every Test Case identified in the first validation activity into Test Procedures. The Test Procedure developed should be automated to the extent possible, as well as the Test Result analysis. The intention is to allow and promote automatic regression test activities.

- **Execution of Test Procedures –** comprises the execution on the test suite of the test procedures implemented in the previous activity. The execution of the test procedures shall generate test logs that shall be analysed according to the success/failure criteria. All “failed” tests shall be reported in the form of RTEMS SMP ISVV Findings to ESA for investigation and subsequent bug correction. The outcome of this activity is the Independent Test Report.


Independent Validation Deliverables
===================================

The following table presents the planned deliverables of the Independent Validation activity:

.. tabularcolumns:: |m{0.20\textwidth}
                    |m{0.74\textwidth}|

.. table::  Independent validation deliverables
  :class: longtable

  +--------------------+----------------------------------------------------------------------------------------------------------------------------+
  |Name                |Description                                                                                                                 |
  +====================+============================================================================================================================+
  |Independent         |Outcome of the “Test Plan and Identification of test cases” activity. The plan shall contain:                               |
  |Validation Plan     |                                                                                                                            |
  |                    |- Description of the testing activities.                                                                                    |
  |                    |                                                                                                                            |
  |                    |- Description of the required resources and test strategy.                                                                  |
  |                    |                                                                                                                            |
  |                    |- List of Test Case Specifications (an appended annex).                                                                     |
  |                    |                                                                                                                            |
  |                    |- Traceability matrix to the test scripts implemented.                                                                      |
  +--------------------+----------------------------------------------------------------------------------------------------------------------------+
  |Independent Test    |Outcome of the “Construction of Test Procedures” activity. This report shall contain:                                       |
  |Procedures          |                                                                                                                            |
  |                    |- List of test scripts implemented.                                                                                         |
  +--------------------+----------------------------------------------------------------------------------------------------------------------------+
  |Independent         |Outcome of the “Execution of Test Procedures” activity. The report shall contain:                                           |
  |Validation Report   |                                                                                                                            |
  |                    |- Description of configuration items used by the test execution.                                                            |
  |                    |                                                                                                                            |
  |                    |- Description of configuration items part of the test results report.                                                       |
  |                    |                                                                                                                            |
  |                    |- test execution status with the PASS/FAIL result.                                                                          |
  |                    |                                                                                                                            |
  |                    |- Reporting of the “failed” results in the format of RIDs (an appended annex).                                              |
  |                    |                                                                                                                            |
  |                    |- List of test scripts used during the test execution.                                                                      |
  |                    |                                                                                                                            |
  |                    |- List of Test Case Specifications (an appended annex, updated w.r.t. version provided within Independent Validation Plan). |
  +--------------------+----------------------------------------------------------------------------------------------------------------------------+


.. _approach:

Approach
========

This independent test case specification is a main activity within RTEMS SMP Independent Validation. Emphasis resides mainly on robustness testing and stress testing, by exercising the software to the limits of its requirements. This test case specification shall be focused on:


Stress, Volume, and Boundary Testing
====================================

Stress testing: a test that evaluates a system or software component at or beyond the limits of its specification; The most common kind of stress test is to measure the maximum load the SUT (System-Under-Test) can sustain for a time, for example the:

- Maximum number of activities that can be supported simultaneously.

- Maximum quantity of data that can be processed in a given time.

It involves subjecting the system to heavy loads or stresses. It should not be confused with volume testing; a heavy stress is a peak of volume of data encountered over a short span of time. This type of testing is applicable to systems that operate under various loads, or interactive, real time and process-control programs.

Volume testing: exercises the SUT with an abnormally large quantity of input data. For example, a compiler might receive a source file with many lines of code, or a database management system with a file containing many records. Time is not the essence in a volume test. Most software has capacity limits. Testers should examine the software documentation for statements about the amount of input the software can accept, and design tests to check that the stated capacity is provided. In addition, testers should look for inputs that have no constraint on capacity, and design tests to check whether undocumented constraints do exist.

Boundary testing: test values, sizes or quantities near the requirements and design limits.


Robustness Testing
==================

Robustness testing involves subjecting the system to exception and unexpected inputs in order to evaluate if it fails when exposed to erroneous input data. Aims to validate the system ability to isolate and minimise the effect of failure and to perform graceful degradation.


Other Types of Testing
======================

Sometimes the boundaries between different types of tests are not precise. Besides, it is considered that some test cases resulting from the testing activities described may be complemented with other types of test cases. Thus, although the driver is the stress and robustness testing, other related types of tests may come out from the activity, like:

 - Function tests

 - Performance tests

 - Resource tests

 - Interface tests

 - Operations tests

 - Error detection and recovery tests

 - Procedure tests

To have a clear understanding of what each test is about, a description of applicable test types is presented in the following table.

.. tabularcolumns:: |m{0.20\textwidth}
                    |m{0.74\textwidth}|

.. table::  Types of tests
  :class: longtable

  +--------------------+--------------------------------------------------------------------------------+
  |Type of Testing     |Description                                                                     |
  +====================+================================================================================+
  |Function testing    |Validates whether each function mentioned in the requirements was implemented   |
  |                    |correctly. Although this is not the main scope here, ISVV tests may             |
  |                    |complement/support other test cases.                                            |
  +--------------------+--------------------------------------------------------------------------------+
  |Performance Testing |Test the specific performance or efficiency requirements of the system, stating |
  |                    |such properties as response times and throughput rates under certain workload   |
  |                    |and configuration conditions.                                                   |
  |                    |                                                                                |
  |                    |Performance requirements should contain quantitative statements about system    |
  |                    |performance. Test cases should be designed to verify:                           |
  |                    |                                                                                |
  |                    | - That all worst-case performance targets have been met.                       |
  |                    |                                                                                |
  |                    | - That nominal performance targets are usually achieved.                       |
  |                    |                                                                                |
  |                    | - Whether any best-case performance targets have been met.                     |
  +--------------------+--------------------------------------------------------------------------------+
  |Resource Testing    |Requirements for the usage of resources such as CPU time, storage space and     |
  |                    |memory may have been set in the SRS. The best way to test for compliance with   |
  |                    |these requirements is to allocate these resources and no more, so that a failure|
  |                    |occurs if a resource is exhausted. If this is not suitable (e.g., it is usually |
  |                    |not possible to specify the maximum size of a particular file), alternative     |
  |                    |approaches are to:                                                              |
  |                    |                                                                                |
  |                    | - Use a system monitoring tool to collect statistics on resource consumption.  |
  |                    |                                                                                |
  |                    | - Check directories for file space used.                                       |
  +--------------------+--------------------------------------------------------------------------------+
  |Interface tests     |System tests should be designed to verify conformance to external interface     |
  |                    |requirements. Interface Control Documents (ICDs) form the baseline for testing  |
  |                    |external interfaces. Simulators and other test tools will be necessary if the   |
  |                    |software cannot be tested in the operational environment. Tools (not debuggers) |
  |                    |should be provided to:                                                          |
  |                    |                                                                                |
  |                    | - Convert data flows into a form readable by human operators.                  |
  |                    |                                                                                |
  |                    | - Edit the contents of data stores.                                            |
  +--------------------+--------------------------------------------------------------------------------+
  |Operations tests    |Operations tests include all tests of human-computer interaction requirements.  |
  |                    |These are essential before the software is delivered to the users. Operations   |
  |                    |tests should be designed to show up deficiencies in usability such as:          |
  |                    |                                                                                |
  |                    | - Instructions That are difficult to follow.                                   |
  |                    |                                                                                |
  |                    | - Commonly used operations with too many steps.                                |
  |                    |                                                                                |
  |                    | - Meaningless error messages.                                                  |
  +--------------------+--------------------------------------------------------------------------------+
  |Error detection and |The purpose to verify if the error detection and recovery functions work        |
  |Recovery Testing    |correctly (how the system has to recover from programming errors, hardware      |
  |                    |failures and data errors).                                                      |
  +--------------------+--------------------------------------------------------------------------------+
  |Procedure Testing   |The objective is to test all the requirements that are related to manual        |
  |                    |procedures that should be executed by people, such procedures are followed by   |
  |                    |the operator, system administrator, etc. Test the user manual through this set  |
  |                    |of tests.                                                                       |
  +--------------------+--------------------------------------------------------------------------------+

Item Success/Failure Criteria
=============================

The definition of the success/failure criteria is essential for an objective test campaign. For the Independent Validation activities, the success/failure criteria are defined for each test case (within each Test Case specification).


Resources Summary
=================

The resources required to perform the Independent Validation activity are here described.

Validation activities will be performed at CRITICAL Software. ESA shall remotely support the Independent Validation team for clarifications during the Independent Validation activities. The security and access rights normally used within CRITICAL Software projects and premises will be used for all artifacts and team members, in addition to those defined in the SoW :ref:`[RD-4]<[RD-4]>` by ESA.

All Validation activities will be performed at CRITICAL Software premises. ESA shall remotely support the Independent Validation team for clarifications during the Independent Validation activities.

The same validation environment as the one being used by the qualification team shall be granted, i.e., GR712 and GR740 boards.

.. _val_env:

Validation Environment
======================

This subsection presents the description of the necessary properties of the test environment. The Independent Validation test campaign can only start after the establishment/confirmation of a test environment that fulfils the environment needs described hereinafter.

To run the validation campaign, one will first use the SPARC/RISCV Instruction Simulator (SIS) included in the QDP that can be executed on a standard Linux platform.


Once tests implementation become stable, and dry-runs completed in the SIS, one shall be able to remotely execute the binaries of the tests on ESA's GR712RC and GR740 boards (access should be ensured when the IVA tasks are to be started).

Besides the remote execution on the above mentioned boards, the ISVV team will also require the following to minimize the risks associated to the testing activity:

- Identification of testing environment experts to support the ISVV team.

- Access granted and tested to the test environment at least 1 month before the start of the IVA activities.

- ISVV team should be able to also execute some existing and documented tests, 1 month before the start of the IVA activities.
