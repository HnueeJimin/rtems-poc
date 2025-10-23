.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _system_overview:

---------------
System Overview
---------------

.. _gen_comments:

General Comments
================

An overall aspect regarding RTEMS, is that it is a reused software in several aspects, namely:

   - In its basis, it has been developed by a community in a generic way, to be used by several types of applications.

   - In its basis, it was not developed taking into consideration the space market:

      - A space profile (refer to :ref:`[RD-4]<[RD-4]>`) had to be applied to it, to filter potentially unsafe and indeterministic features
        (from a mission-critical software point of view, e.g., dynamic memory allocation or the use of external libraries).

      - European Cooperation for Space Standardization (ECSS) standards demanded documentation had to be created/added.

      - As in mission-critical software one shall only include code that is actually needed/used in flight, different versions have to be generated for
        different targets/boards and feature combinations (e.g., Symmetric Multiprocessing or Uni-core):

      - Within the scope of this activity, four default RTEMS Qualification Data Packages (QDP)s are being verified. Those address two different target boards
        over two distinct execution configurations, the Uni-core and Symmetric Multiprocessing (SMP) configurations.

      - These QDPs are derived from the main line of the RTEMS software repository, as part of the RTEMS 6 release.

.. _val-scope:

Validation Scope and Activities
===============================

As mentioned in the RTEMS SMP ISVV Plan :ref:`[AD-2]<[AD-2]>`, the scope of the independent validation campaign envelops the GR712RC and GR740 boards with the
SMP enabled/disabled build configurations (four variants), all at a criticality level B. It should be noted that all documentation related to the software items
under validation is also applicable for the validation activities (e.g., user manuals).
Within the identified scope, these validation tests focus on a selected subset of the RTEMS according to a selection process subject to criteria such as criticality,
results of prior verification activities, coverage by prior validation activities, robustness issues, RTEMS test suite constraints, etc.

The Independent Validation for the RTEMS SMP includes the following activities:

   - **Test Plan and Identification of test cases -** comprises the identification of all the necessary resources and test strategy. The evaluation, selection,
     specification, and review of the test cases to be executed are also performed in this activity.
     The outcome of the activity is the Independent Validation Test Plan :ref:`[AD-3]<[AD-3]>`,
     containing/referencing all the test cases specification.

   - **Construction of Test Procedures –** implementation of every Test Case identified in the first validation activity into Test Procedures.
     The Test Procedure developed should be automated to the extent possible, as well as the Test Result analysis. The intention is to allow and promote
     automatic regression test activities.

   - **Execution of Test Procedures –** comprises the execution on the test suite of the test procedures implemented in the previous activity.
     The execution of the test procedures shall generate test logs that shall be analysed according to the success/failure criteria.
     All “failed” tests shall be reported in the form of RTEMS SMP ISVV Findings to ESA, for investigation and subsequent bug correction.
     The outcome of this activity is the Independent Test Report (this document).

.. _val_env:

Validation Environment
======================

This subsection presents the description of the properties of the test environment.

To run the validation campaign, it was first used the SPARC/RISCV Instruction Simulator (SIS) included in the QDP, executed on a standard Linux platform.

Once the tests' implementation became stable, and dry-runs completed in the SIS, the tests were executed on a GR712RC board at Critical.
After the binaries of the tests were remotely executed on ESA's GR712RC and GR740 boards.

.. _val_config:

Used Configuration
==================

The version of the System Under Test (SUT, i.e., the RTEMS SMP) that as been exercised in the last Independent Validation (IVA) Test Campaign,
and reported in the last issue of this document, has been the one to be included within the Qualification Data Pack (QDP)
release 5 (refer to ESA dedicated `RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_ web site).
There one can also refer to this QDP's Software Configuration File (SCF) / Software User Manual (SUM) for further configuration details.
The version of all the used tools (e.g., compilers, SPARC Instruction Simulator, etc.) have also been the ones already provided within the same RTEMS SMP QDP Release 5.
The specific steps needed to reproduce this Independent Validation campaign are also described within a dedicated README.txt file as detailed within :ref:`annex-B`.