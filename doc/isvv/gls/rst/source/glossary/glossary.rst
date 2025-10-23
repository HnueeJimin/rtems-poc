.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

Terms, Definitions and Abbreviated Terms
=========================================

.. _definitions-section:

===========
Definitions
===========


    Activity
        A defined body of work to be performed, including its required input and output information.

    Agency
        Is the short description of the European Space Agency (ESA).

    Applicable Document
        A document is considered applicable if it complements the document. All its content is directly applied as if it was stated as an annex of the document.

    Critical Item or Component
        It is used as a common term denoting critical system function, critical software requirement, critical software component, or critical software unit.

    Cyclomatic Complexity
        Also designated CC and Defined by Thomas McCabe, it is easy to understand and calculate. This metric considers the control logic in a procedure. It is a measure of structural complexity (CC = Number of decisions + 1). It provides information regarding the number of recommended tests per function as well as valuable inputs regarding the software complexity, testability and maintainability. As so, a Low complexity is desirable.

    Cyclomatic complexity with Booleans
        "Also designated CC2, it extends cyclomatic complexity by including Boolean operators in the decision count. Whenever a Boolean operator (And, Or, Xor ...) is found within a conditional statement, CC2 increases by one. The reasoning behind CC2 is that a Boolean operator increases the internal complexity of a decision. CC2 counts the ""real"" number of decisions, regardless of whether they appear as a single conditional statement or split into several statements. Instead of using Boolean operators to combine decisions (x=1 And y=2), one could as well split the decisions into several sub-conditions (If x=1 Then If y=2 Then). CC2 is immune to this kind of restructuring, which might be well justified to make the code more readable. On the other hand, one can decrease CC simply by combining decisions with Boolean operators, which may not make sense. Including Boolean operators in cyclomatic complexity was originally suggested by Thomas McCabe. In this sense, both CC and CC2 are ""original"" cyclomatic complexity measures. CC2 is also known as ECC extended cyclomatic complexity or strict cyclomatic complexity."

    Cyclomatic complexity without Cases
        Also mentioned as CC3, equals the regular CC metric, but each Select Case block is counted as one branch, not as multiple branches. In this variation, a Select Case is treated as if it were a single big decision. This leads to considerably lower complexity values for procedures with large Select Case statements. In many cases, Select Case blocks are simple enough to consider as one decision, which justifies the use of CC3. CC3 is sometimes called modified cyclomatic complexity.

    Dependability
        "Collective term used to describe the availability performance and its influencing factors: reliability performance, maintainability performance and maintenance support performance. NOTE: Dependability is used only for general descriptions in non-quantitative terms."

    ISVV Customer
        An organization or person that receives an ISVV service. The ISVV customer is one of the two parties of an ISVV contract, the other being the ISVV Supplier.

    ISVV Level
        A number on an ordinal scale assigned to a software component or function to designate the required level of verification and validation to apply to the component or function. The ISVV level is defined from 0 to 2, with 0 meaning no ISVV, 1 meaning light ISVV, 2 meaning rigorous ISVV.

    ISVV Supplier or Contractor
        "An organization or person that provides an ISVV service. The ISVV Supplier is one of the two parties of an ISVV contract, the other being the ISVV Customer. The ISVV Supplier must have full technical, managerial, and financial independence with respect to the ISVV Customer (in some cases independence is reduced; there can be various degrees of independence). In this project the term ‘ISVV Supplier’ indicates the RTEMS SMP ISVV activities supplier."

    Item
        Item is used as a common term denoting system function, software requirement, software component, or software unit.

    Prime or Prime Contractor
        Is the role of European Space Agency (ESA) for RTEMS SMP ISVV.

    Reference Document
        A document is considered a reference if it is referred but not applicable to the document. Reference documents are mainly used to provide further reading.

    Safety
        System state where an acceptable level of risk with respect to:
        - fatality
        - injury or occupational illness
        - damage to launcher hardware or launch site facilities
        - damage to an element of an interfacing manned flight system
        - the main functions of a flight system itself
        - pollution of the environment, atmosphere or outer space, an
        - damage to public or private property is not exceeded

    Software Component
        Part of a software system.

    Software Unit
        Separately compilable piece of source code.

    Test Case
        A specification of a test in terms of:
        - a description of the purpose of the test
        - preconditions (e.g., the state of the software under test)
        - actions
        - post condition (expected reaction)

    Test Procedure
        The instantiation of a test case, using a specific test language.

    Validation
        Software process to confirm that the requirements baseline functions and performances are correctly and completely implemented in the final product. [ECSS-E-ST-40C]

    Verification
        Software process to confirm that adequate specifications and inputs exist for any activity, and that the outputs of the activities are correct and consistent with the specifications and input. [ECSS-E-ST-40C]


.. _acronyms-section:

==========================
Acronyms and Abbreviations
==========================



    AD
        Applicable Document

    AR
        Acceptance Review

    ASW
        Application Software

    BSP
        Board Support Package

    CAR
        Code Analysis Review

    CC
        Cyclomatic Complexity (refer also to definitions section)

    CC2
        Cyclomatic Complexity with Booleans (refer also to definitions section)

    CC3
        Cyclomatic Complexity without Cases (refer also to definitions section)

    CCN
        Contract Change Notice

    CDR
        Critical Design Review

    CFI
        Customer Furnished Item

    CI
        Configuration Item

    CIL
        Configuration Item List

    CLOC
        Count Lines of Code (SW Tool)

    CMP
        Configuration Management Plan

    COTS
        Commercial off-the-shelf

    CRC
        Cyclic Redundancy Check

    CSW
        Critical Software (the ISVV supplier)

    DDF
        Design Definition File

    DDR
        Detailed Design Review

    DJF
        Design Justification File

    DL
        Deliverable

    DP
        Data Package

    EC
        European Commission

    ECSS
        European Cooperation for Space Standardization

    EP
        Execution Platform

    ESA
        European Space Agency (the ISVV Costumer)

    FDIR
        Failure Detection Isolation and Recovery

    FM
        Final Meeting

    FMEA
        Failure Mode and Effects Analysis

    FMECA
        Failure Mode, Effects, and Criticality Analysis

    FTP
        File Transfer Protocol

    GCC
        GNU Compiler Collection

    GNSS
        Global Navigation Satellite System

    GPS
        Global Positioning System

    HA
        Hazard Analysis

    HIS
        High Integrity Systems

    HK
        Housekeeping (a type of spacecraft telemetry)

    HSIA
        Hardware/Software Interaction Analysis

    HW
        Hardware

    ICD
        Interface Control Document

    IFM
        ISVV Final Meeting

    IFR
        ISVV Final Report

    IPR
        ISVV Progress Report

    IPSR
        ISVV PA Status Report

    IRD
        Interface Requirements Document

    ISVV
        Independent Software Verification and Validation

    ISVVL
        ISVV Level

    IT
        Integration Tests

    ITT
        Invitation To Tender

    IVA
        Independent Validation

    IVE
        Independent Verification

    IVR
        Independent Validation Review

    IVTPR
        Independent Validation Test Plan Review

    KOM
        Kick-Off Meeting

    ML
        Milestone

    N/A
        Not Applicable

    NCR
        Non-Conformance Report

    NCTS
        Non-Conformance Tracking System

    NDA
        Non-Disclosure Agreement

    OBSW
        On-Board Software

    PA
        Product Assurance

    PAP
        Product Assurance Plan

    PDR
        Preliminary Design Review

    PF
        Platform

    PM
        Either Project Manager or Processor Module

    PMP
        Project Management Plan

    PrM
        Progress Meeting

    PRO
        Proposal

    PUS
        Packet Utilisation Standard

    QA
        Quality Assurance

    QMS
        Quality Management System

    QDP
        Qualification Data Package

    QR
        Qualification Review

    QT
        Qualification Toolchain

    RAMS
        Reliability, Availability, Maintainability and Safety

    RB
        Requirements Baseline

    RD
        Reference Document

    RFD
        Request For Deviation

    RFI
        Request For Information

    RFW
        Request For Waiver

    RID
        Review Item Discrepancy

    RTEMS
        Real-Time Executive for Multiprocessor Systems (RTEMS). Formerly Real-Time Executive for Missile Systems and then Real-Time Executive for Military Systems

    RTOS
        Real Time Operating System

    SBR
        Software Budget Report

    SCAR
        Software Criticality Analysis Report

    SDP
        Software Development Plan

    SDVE
        Software Development and Validation Environment

    SMP
        Symmetric Multiprocessing

    SOC
        Statement of Compliance

    SoW
        Statement of Work

    SPF
        Single Point Failure

    SPLINT
        Secure Programming Lint (static code analyser)

    SPR
        Software Problem Report

    SRR
        Software Requirements Review

    SRS
        Software Requirements Specification

    SSS
        Software System Specification

    SVF
        Software Validation Facility

    SW
        Software

    SW-PA
        Software Product Assurance

    TAR
        Technical Specification Analysis Review

    TBC
        To be Confirmed

    TBD
        To be Defined

    TC
        Telecommand

    TM
        Either Technical Manager or Telemetry

    TRB
        Test Review Board

    TRR
        Test Readiness Review

    TS
        Technical Specification

    UCC
        Unified Code Count (SW Tool)

    UT
        Either Unit Tests or Unit Testing

    VAR
        Validation Analysis Review

    WBS
        Work Breakdown Structure

    WP
        Work Package

    WPD
        Work Package Description

    WRT / w.r.t.
        with respect to










