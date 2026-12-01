# Design decisions

## 1. Why policy precedes Gemini
An LLM is probabilistic and may produce plausible but unsafe output. The deterministic risk and policy modules run first and own authorization. Gemini is an analysis component only.

## 2. Why a separate risk score and policy decision
A risk score is a triage signal. A policy decision is an enforceable boundary. A high score can require review; certain action types (such as autonomous diagnosis or prescribing) are blocked regardless of score.

## 3. Why no autonomous medical agent
The challenge explicitly asks about high-criticality automation. The responsible answer is bounded assistance, not a medical agent that makes clinical decisions. The prototype blocks diagnosis, prescription, treatment and emergency-triage actions.

## 4. Why demo mode
Reviewers can execute the project without credentials. When configured, Gemini adds narrative analysis, but cannot change policy outcomes.

## 5. Why no quantum SDK
The requested task is comparative analysis, not a specified quantum algorithm. Claiming a quantum advantage without a benchmark would be misleading. A future experiment should choose a narrow optimization problem, define a classical baseline and measure actual performance on available hardware.
