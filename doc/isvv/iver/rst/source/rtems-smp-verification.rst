.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _rtems-smp-verif-chap:

**********************
RTEMS SMP Verification
**********************

.. toctree::
    :maxdepth: 5
    
    rtems-smp-verification/general-comments
    rtems-smp-verification/requirements-verification/req-verification
    rtems-smp-verification/arch-design-verification/arch-design-verification
    rtems-smp-verification/source-code-verification/source-code-ver
    rtems-smp-verification/formal-methods/formal-methods-activity

.. _qt-use-verification:

Qualification Toolchain Verification
====================================

At the ISVV project start there was an overall verification activity as to assert the toolchain that generates the RTEMS SMP Qualification Data Packs (QDPs).
That activity was executed in the scope of other workpackage and has been descried and reported as part of :ref:`[RD-13]<[RD-13]>`.

The Qualification Data Pack (QDP) release inspected during this activity has been the QDP release 3, as provided in ESA dedicated 
`RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_. There one can also refer to this QDP's Software Configuration File
(SCF) / Software User Manual (SUM) for further configuration details.

.. _test-site-verification:

Test Suite Verification
=======================

A verification activity also took place to inspect the Test Suite used assert the generated Qualification Data Packs (QDPs).
That activity was executed in the scope of other workpackage and has been descried and reported as part of :ref:`[RD-14]<[RD-14]>`.

The Qualification Data Pack (QDP) release inspected during this activity has been the QDP release 2, as provided in ESA dedicated 
`RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_. There one can also refer to this QDP's Software Configuration File
(SCF) / Software User Manual (SUM) for further configuration details.