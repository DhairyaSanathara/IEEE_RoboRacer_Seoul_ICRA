# Voice note, 10 Dec 2026 12:53 AM (6 min): English transcript and action list

Transcribed on 9 Dec 2026 with Whisper large-v3, run locally. The speech is a Hindi/English mix, and the model gave it back as English. Words in [brackets] are my corrections of words it clearly misheard (for example "cloud" for Claude, or "Rover Racer" for RoboRacer). Lines marked (unclear) are my best guess.

## Transcript (cleaned English)

So, we will be participating in IEEE [RoboRacer], right? It's a competition organised by IEEE, and they have run many editions of it.

So first of all, Dhairya, collect data on the tracks of every competition. First try to understand what the competition is about and what they actually expect. So what kind of knowledge base will you create?

First, download the PDF of every page on the official website. That is one knowledge base.

Once you have done that, put all 57 repositories inside [Claude], where you can use [Claude] credits. I think you have about $100 of credits. With those credits, give it the links to all 57 repositories and tell it to analyse all of this and help us prepare to win the competition in 2027. Once it has all the links, all the competitions and all the repos, tell it: this is the knowledge base.

Then talk about the chassis: how will I make a chassis in SolidWorks? Give it the CAD of the current chassis, the CAD of this chassis, as many CADs as you can. Ask it: should I make my own, or use this one? Which is the better choice? If I make my own, what material should I use? Which simulation can I run it in? Cost-effective, lightweight. Which one will be good at the [apex], which one in a [chicane], which one on a [straight]?

Then ask it other things: if we want to win this competition, how do we choose sensors? Will we use LiDAR or not? If we use a camera, should it be for rear view or only front view? The purpose of a rear view: if a car is coming from behind, we judge its speed and take our best racing line. Ask it many predictable questions like this.

Then ask: if we have to pre-train on the camera, how do we tell whether what is in front of us is a car or a barricade? How will we do that?

We are building on ROS 2, so first: how will we use the camera in ROS 2? Should we use a [wheel] encoder or not (unclear)? Which one specifically? Which one will be cost-effective and useful?

We now have a [Hobbywing QuicRun] Fusion SE motor, 1800 KV. Put its documentation in. You should have the motor documentation, the capabilities of the Jetson Nano, and the [RealSense] D435 datasheet. STM32 CubeIDE, Nucleo [F401RE]: that is our specific STM32. Should we use ultrasonics?

Ask it for the whole sensor stack: the most optimised sensor stack, on the best chassis we choose, with the best motor and the best hardware. And then the software innovation that can help us win.

These are all the knowledge bases you need to create. Go systematically: documentation of everything, datasheets, your doubts, all the race tracks so far.

In ROS 2, should I make the physics of all the race tracks really good, or only one? If we make it really good, how will we simulate its physics? Which sensors can we simulate?

Tell it that by February we will have a Bosch chassis. We will build on this chassis. How do we prepare this chassis? First manual driving, then software-in-the-loop, then hardware-in-the-loop, then controller-in-the-loop. How can we later move our whole system onto the new chassis so that it doesn't take much work? We should only have to optimise with testing, with no need to change the whole code base.

Tell it that there is already an experienced Bosch person in our team who has this whole stack. Give it his stack too, which he made. If you can give it the STM32 code, give that too. Tell it we already have these two people with experience. Then tell it that we have someone with production and manufacturing experience, and someone who understands LLMs and prompt engineering.

So whatever you do, spend the whole next day, whenever you can, just collecting your knowledge base data. Once you have that data, put it into [Claude]. Run it locally... locally your PC doesn't have the capacity, so do as much as possible on the cloud.

And before that, smartly, make your own GitHub repo for your own understanding. Then tell it that everything you have given it is your personal understanding, and that you will share it in the team's presentation discussion. Because on Saturday the task allotment happens. Your whole planning and finalisation happens then: how you will work to the deadlines. You will bring that website in PDF format. There will be a timeline too. So how can we do everything on this cut-to-cut deadline? Tell it that I am trying.

There will be no track in our lab, so how will we make our own track? How will we put in different friction surfaces? If there is tarmac, how will we use tarmac? Tarmac is basically a damper. So how will we make different grips? Which tyre should we make? We should design the tyre ourselves for maximum grip on our surface, so that it runs at the right temperature and the right speed.

Think about every aspect. Break this car into 10,000 parts and try to understand every part and its purpose. From that we will extrapolate to the bigger chassis.

The whole project should be like this: software-in-the-loop, hardware-in-the-loop, design, CAD, testing, computer vision, deep learning, CNN, [U-Net] architecture, and more: semantic segmentation, instance segmentation, how will we verify pixels?

Try to understand everything from A to Z first, in three days (unclear: "of March"). Do this until Saturday morning. You will have a good pathway by Saturday night. Use [Claude] for three days, get your planning done, verify it, make the learning material, make this, make that. Don't mess up the whole [Claude context].

## Actions the note asks for

**Due Saturday 12 Dec 2026 (task allotment and planning meeting)**
1. Download every page of the official RoboRacer website as PDFs (knowledge base 1).
2. Collect all 57 repositories (the f1tenth / RoboRacer GitHub org) and the track data from every past competition, and have Claude analyse them into a "how to win 2027" knowledge base.
3. Collect datasheets and docs: Hobbywing QuicRun Fusion SE 1800 KV motor, Jetson Nano, Intel RealSense D435, STM32 Nucleo-F401RE + CubeIDE.
4. Get the experienced BFMC member's full stack (including STM32 code) into the knowledge base.
5. Make your own GitHub repo for your notes and understanding.
6. Prepare your personal understanding, the website PDFs and a timeline for the team presentation on Saturday.

**Questions the knowledge base must answer**
7. Chassis: build our own (SolidWorks) or use an existing one? Material, cost, weight, simulation, and behaviour at apex, chicane and straight. Feed it every CAD we have.
8. Sensors: LiDAR or not; front camera, rear camera (rear car speed to defend the racing line); wheel encoder (unclear); ultrasonics; the most optimised overall stack.
9. Perception: pre-train the camera to tell cars from barricades; ROS 2 camera pipeline; CNN, U-Net, semantic and instance segmentation; pixel verification.
10. Simulation: one high-fidelity track or all tracks; how to simulate physics and which sensors.
11. Bosch (BFMC) chassis arriving by February: manual driving, then SIL, then HIL, then controller-in-the-loop, with a code base that ports to the race chassis without rewrites.
12. Lab track: build our own, with different friction surfaces (tarmac), and design tyres for grip, temperature and speed.
13. Break the car down part by part (purpose of each), to extrapolate to the bigger chassis.

**Team roles mentioned:** Dhairya (knowledge base, planning), the experienced BFMC member (full stack + STM32), a production/manufacturing member, and an LLM/prompt-engineering member.

## Things that differ from what the project has assumed so far
- Compute named in the note is a **Jetson Nano** and the camera a **RealSense D435**. The current plan assumes a Jetson Orin-class board and a ZED X Mini. The Jetson Nano is old (end of life, JetPack 4 only, no ROS 2 Jazzy). Decide this on Saturday.
- Motor named: QuicRun Fusion SE 1800 KV. Check it against the rule (one motor, torque at most 0.237 N·m + 10%).
