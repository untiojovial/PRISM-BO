---
geometry: margin=2.5cm
fontsize: 11pt
---

Eduardo Pérez González  
Independent researcher, Spain  
eduperez2000g@gmail.com

To the Editor-in-Chief, IEEE Transactions on Robotics

**Submission of a regular paper: "Exact Early Stopping for Replay-Based Comparison of Visual SLAM Configurations under Unknown Run Coupling"**

Dear Editor-in-Chief,

I submit the enclosed manuscript for consideration as a regular paper in the IEEE Transactions on Robotics.

Before a new configuration of a robot's SLAM system replaces the current one, it is often compared with it by replaying recorded data under perturbations. With multithreaded back ends these replays are expensive and not repeatable, so the pairing of the runs of the two configurations is unknown. The paper shows how to stop such a comparison early without ever changing its outcome, and what that costs:

- the cheapest certificate is a single-threshold cut, and the cheapest refutation a minimum-cost matching;
- online audits face lower bounds of $2(h+1)$ when authorizing and $2n-h$ when refuting, and the paper gives rules that meet or approach them; the main theorems are machine-checked in Lean 4;
- two preregistered studies with ORB-SLAM3 on KITTI, TUM RGB-D and EuRoC MAV evaluate the method. Both confirmed the saving in replay cost. The second, a prospective test of a loss computed against the reference trajectory, did not confirm its safety hypothesis. The paper reports this negative result in full, together with the analyses that locate where the method fails.

I believe the paper suits the Transactions because it joins a formal analysis with an evaluation on a real robotic perception system, under protocols registered before the test data were seen. The code, the sealed records and both registrations are public (https://github.com/untiojovial/PRISM-BO; https://osf.io/49v8u and https://osf.io/zu6g3).

The manuscript has not been published and is not under consideration elsewhere. I have no conflicts of interest, and the work received no external funding. As IEEE policy requires, the Acknowledgment discloses the use of an AI system (Claude, Anthropic) in this work and the level of that use.

Sincerely,

Eduardo Pérez González
