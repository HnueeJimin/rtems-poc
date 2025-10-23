.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _applicable-isvv-guide-checklists-annex:


********************************
Applicable ISVV Guide Checklists
********************************


The following sub-annexes present the applicable ISVV Guide :ref:`[RD-3]<[RD-3]>` checklists (as within its Annex G),
which are applicable for the activities within the scope of this RTEMS SMP verification (refer also to :numref:`subscopes-independent-verification-table`).
For each check item, these have within the ‘Verified’ column either a ‘N/A’ (if the checking is not applicable for the current scope),
a ‘Yes’ (if it has been verified, but no related issues have been identified), a ‘No’ (if for some listed reason a check item has not been verified)
or a list of findings related with the check (on which details can be found within respective subsection of :ref:`Annex B<list-of-isvv-findings>`).




Requirements Verification Checklists
====================================

The following tables present the ISVV Guide :ref:`[RD-3]<[RD-3]>` checklists (as within its Annex G.1) which are applicable to the
RTEMS SMP requirements verification (refer also to :numref:`isvv-tasks-req-table`). For any discovery regarding a given checklist item,
the ‘Verified’ column mentions the ISVV finding number as in :ref:`Annex B.1<annex_b1>` (:ref:`annex_b1`).


.. toctree::
   :maxdepth: 4
   :caption: Contents

   technical-spec-verification-isvv-checklists/annex-a1


.. _design-checklists:


Architecture and Design Verification Checklists
===============================================

The following tables present the ISVV Guide :ref:`[RD-3]<[RD-3]>` checklists (as within its Annex G.2) which are applicable to the
RTEMS SMP architecture and design verification (refer also to :numref:`isvv-tasks-arch-design-table`). For any discovery regarding a given checklist item,
the ‘Verified’ column mentions the ISVV finding number as in :ref:`Annex B.1<annex_b2>` (:ref:`annex_b2`).


.. toctree::
   :maxdepth: 4
   :caption: Contents

   design_analysis_isvv_checklists/annex-a2


.. _code-checklists:


Source Code Verification Checklists
===================================

The checklist followed for the code verification activity has been presented within section 4.3.1.3 of the  ISVV Plan :ref:`[AD-18]<[AD-18]>`.
Moreover, the filled checklist (after having performed the source code verification), is included within the workbook
CSW-RTEMSISVV-2021-RPT-04960_7-rtems-smp-independent-verification-report-code-annex that goes along with this report ('Checklist' sheet).

