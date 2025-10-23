.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _gen_comments:

General Comments
================

An overall aspect regarding RTEMS, is that it is a reused software in several aspects, namely:

   - In its basis, it has been developed by a community in a generic way, to be used by several types of applications.

   - In its basis, it was not developed taking into consideration the space market:

      - A space profile (refer to :ref:`[RD-15]<[RD-15]>`) had to be applied to it, to filter potentially unsafe and indeterministic features
        (from a mission-critical software point of view, e.g., dynamic memory allocation or the use of external libraries).

      - European Cooperation for Space Standardization (ECSS) standards demanded documentation had to be created/added.

      - As in mission-critical software one shall only include code that is actually needed/used in flight, different versions have to be generated for
        different targets/boards and feature combinations (e.g., Symmetric Multiprocessing or Uni-core):

      - Within the scope of this activity, four default RTEMS Qualification Data Packages (QDP)s are being verified. Those address two different target boards
        over two distinct execution configurations, the Uni-core and Symmetric Multiprocessing (SMP) configurations.

      - These QDPs are derived from the main line of the RTEMS software repository, as part of the RTEMS 6 release.
