# Device catalog

799 OpenMHS market devices, grouped by category. Install any of them into the OpenAI4S Lab with
`openai4s lab add <id>`; every page has the standalone and MCP commands too. Search and filter on
[https://mhs.openai4s.org/market/](https://mhs.openai4s.org/market/). "Checked on" lists the backends the package's gate passed on: 221 simulations also passed on their real upstream simulator and can be run there (`--backend sim`).

[Simulation (445)](#simulation) · [Electronics and measurement (109)](#electronics-and-measurement) · [Sensors and cameras (46)](#sensors-and-cameras) · [Motion control (40)](#motion-control) · [Robot arms and grippers (36)](#robot-arms-and-grippers) · [Liquid handling and fluidics (33)](#liquid-handling-and-fluidics) · [Optics and microscopy (31)](#optics-and-microscopy) · [Mobile robots (21)](#mobile-robots) · [Thermal and process control (21)](#thermal-and-process-control) · [Spectroscopy (13)](#spectroscopy) · [Other devices (4)](#other-devices)

## Simulation

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [ABC bimanual YAM simulation](playground/robots/amazon-far__abc/README.md) | simulated | R0 | fake | `openai4s lab add robots/amazon-far__abc` |
| [ACT bimanual ViperX insertion scene (MuJoCo model)](playground/robots/tonyzhaozh__act/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tonyzhaozh__act` |
| [AD-SDL Digital Twin centrifuge bimanual OpenArm Mimic environment](playground/labs/ad-sdl__digitaltwin/README.md) | simulated | R0 | fake | `openai4s lab add labs/ad-sdl__digitaltwin` |
| [Adroit 24-DOF hand (MuJoCo model)](playground/robots/vikashplus__adroit/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vikashplus__adroit` |
| [Aerial Autonomy Stack AASEnv-v0 (Gymnasium)](playground/robots/jacopopan__aerial-autonomy-stack/README.md) | simulated | R0 | fake | `openai4s lab add robots/jacopopan__aerial-autonomy-stack` |
| [AgiBot X1 DH stand training environment (X1DHStandEnv)](playground/robots/agibottech__agibot_x1_train/README.md) | simulated | R0 | fake | `openai4s lab add robots/agibottech__agibot_x1_train` |
| [AgileX PiPER (MuJoCo Menagerie)](playground/robots/google-deepmind__mujoco_menagerie/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/google-deepmind__mujoco_menagerie` |
| [AgileX PiPER Isaac Sim MJCF](playground/robots/agilexrobotics__piper_isaac_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/agilexrobotics__piper_isaac_sim` |
| [AgileX Scout V2 Gazebo empty world](playground/robots/agilexrobotics__ugv_gazebo_sim/README.md) | simulated | R2 | fake | `openai4s lab add robots/agilexrobotics__ugv_gazebo_sim` |
| [AirGym AirSim quadrotor environment (simulated)](playground/robots/kjell-k__airgym/README.md) | simulated | R0 | fake | `openai4s lab add robots/kjell-k__airgym` |
| [AirSim-RL car environment (legacy Gym, AirSim simulator)](playground/robots/hoangtranngoc__airsim-rl/README.md) | simulated | R0 | fake | `openai4s lab add robots/hoangtranngoc__airsim-rl` |
| [ALOHA bimanual arm (MuJoCo model)](playground/robots/google-deepmind__aloha_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/google-deepmind__aloha_sim` |
| [AM-Bench PressButton (free end-effector, absolute PID pose)](playground/robots/ambench__ambench/README.md) | simulated | R0 | fake | `openai4s lab add robots/ambench__ambench` |
| [ANYmal B quadruped (MuJoCo model)](playground/robots/nico-bohlinger__one_policy_to_run_them_all/README.md) | simulated | R0 | fake | `openai4s lab add robots/nico-bohlinger__one_policy_to_run_them_all` |
| [ARCLE RawARCEnv-v0 (ARC grid environment)](playground/robots/confeitohs__arcle/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/confeitohs__arcle` |
| [ArduPilot SITL Gazebo plugin (ROS 1 surface)](playground/robots/aurelienroy__ardupilot_sitl_gazebo_plugin/README.md) | simulated | R0 | fake | `openai4s lab add robots/aurelienroy__ardupilot_sitl_gazebo_plugin` |
| [Assistive Gym HumanTesting-v1 (PyBullet human arm test)](playground/robots/healthcare-robotics__assistive-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/healthcare-robotics__assistive-gym` |
| [asteriscrack BipedRobot MuJoCo V2 (MujocoV2-v0)](playground/robots/asteriscrack__bipedrobot/README.md) | simulated | R0 | fake | `openai4s lab add robots/asteriscrack__bipedrobot` |
| [AutoBio DexHand021 right hand (MuJoCo model)](playground/labs/autobio-bench__autobio/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/autobio-bench__autobio` |
| [AUVTracking_v0 (HoloOcean AUV target tracking)](playground/robots/ice-mao__rl_auv_tracking/README.md) | simulated | R0 | fake | `openai4s lab add robots/ice-mao__rl_auv_tracking` |
| [AV-ALOHA gym_guided_vision InsertPeg (3 arms)](playground/robots/soltanilara__av-aloha/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/soltanilara__av-aloha` |
| [BallBalanceEnv MuJoCo model (ball balancing)](playground/robots/denisgriaznov__custommujocoenviromentforrl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/denisgriaznov__custommujocoenviromentforrl` |
| [BARK-ML highway-v0 (continuous highway driving)](playground/robots/bark-simulator__bark-ml/README.md) | simulated | R0 | fake | `openai4s lab add robots/bark-simulator__bark-ml` |
| [bcr_bot MuJoCo small-warehouse simulation](playground/robots/blackcoffeerobotics__bcr_bot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/blackcoffeerobotics__bcr_bot` |
| [bdx scene (robot-universe)](playground/robots/linqi-ye__robot-universe/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/linqi-ye__robot-universe` |
| [BEHAVIOR-1K OmniGibson environment (simulated)](playground/robots/stanfordvl__behavior-1k/README.md) | simulated | R0 | fake | `openai4s lab add robots/stanfordvl__behavior-1k` |
| [Berkeley Humanoid rough-terrain velocity task (Isaac Lab)](playground/robots/hybridrobotics__isaac_berkeley_humanoid/README.md) | simulated | R0 | fake | `openai4s lab add robots/hybridrobotics__isaac_berkeley_humanoid` |
| [BeyondMimic Tracking-Flat-G1-v0 (Isaac Lab manager-based environment)](playground/robots/hybridrobotics__whole_body_tracking/README.md) | simulated | R0 | fake | `openai4s lab add robots/hybridrobotics__whole_body_tracking` |
| [BiGym 2.0 DrawerTopOpenG1 (G1 humanoid manipulation)](playground/robots/swirl-uk__bigym2/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/swirl-uk__bigym2` |
| [BiGym DrawerTopOpen (H1 analytic fake)](playground/robots/neuracoreai__bigym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/neuracoreai__bigym` |
| [Bimanual cooking kitchen (MuJoCo scene)](playground/robots/froststar16__bimanual-cooking-sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/froststar16__bimanual-cooking-sim` |
| [BlindVLA ManiSkill Empty-v1 (Panda)](playground/robots/cognitiveaisystems__blindvla/README.md) | simulated | R0 | fake | `openai4s lab add robots/cognitiveaisystems__blindvla` |
| [BlueSky-Gym DescentEnv-v0 (vertical control)](playground/robots/tudelft-cns-atm__bluesky-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tudelft-cns-atm__bluesky-gym` |
| [Booster T1 MotionTracking-v0 (Isaac Lab manager-based environment)](playground/robots/boosterrobotics__booster_train/README.md) | simulated | R0 | fake | `openai4s lab add robots/boosterrobotics__booster_train` |
| [Botianhao humanoid MuJoCo model](playground/robots/botianhao__humanoid_control/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/botianhao__humanoid_control` |
| [BrickSim state-based Lego assemble-brick environment (Isaac Lab)](playground/robots/intelligent-control-lab__bricksim/README.md) | simulated | R0 | fake | `openai4s lab add robots/intelligent-control-lab__bricksim` |
| [bsk_rl SatelliteTasking-v1 (satellite tasking simulation)](playground/robots/avslab__bsk_rl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/avslab__bsk_rl` |
| [Building Energy Storage Simulation (battery, solar and price-varying grid)](playground/robots/tobirohrer__building-energy-storage-simulation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tobirohrer__building-energy-storage-simulation` |
| [CALVIN PlayTableSimEnv (PyBullet table-top environment)](playground/robots/mees__calvin_env/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mees__calvin_env` |
| [Care-O-bot Gazebo simulation scene](playground/robots/ipa320__cob_simulation/README.md) | simulated | R0 | fake | `openai4s lab add robots/ipa320__cob_simulation` |
| [CARLA GymDrive (carla-rl-gym-v0)](playground/robots/angelomorgado__carla-gymdrive/README.md) | simulated | R0 | fake | `openai4s lab add robots/angelomorgado__carla-gymdrive` |
| [Cassie MuJoCo simulation](playground/robots/osudrl__cassie-mujoco-sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/osudrl__cassie-mujoco-sim` |
| [CaT Solo12 locomotion environment (Isaac Lab simulation)](playground/robots/gepetto__constraints-as-terminations/README.md) | simulated | R0 | fake | `openai4s lab add robots/gepetto__constraints-as-terminations` |
| [ChemGymRL GenWurtzExtract-v2 extraction bench](playground/labs/chemgymrl__chemgymrl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/chemgymrl__chemgymrl` |
| [ChemistryLab ExtractWorld_0-v1](playground/labs/cleanit__chemistrygym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/cleanit__chemistrygym` |
| [collab_qrc MuJoCo VLM exploration scene](playground/robots/hanshangzhu__collab_qrc/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hanshangzhu__collab_qrc` |
| [CoppeliaSim cart-pole (chauby/coppeliasimrl)](playground/robots/chauby__coppeliasimrl/README.md) | simulated | R0 | fake | `openai4s lab add robots/chauby__coppeliasimrl` |
| [CoppeliaSim UR5 reaching environment v3 (legacy Gym)](playground/robots/qiangwang-academic__ur5e_robot_gym_env_real_and_sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/qiangwang-academic__ur5e_robot_gym_env_real_and_sim` |
| [Coppolam ROS MAV swarm simulator (uav1)](playground/robots/coppolam__ros_mav_swarm_simulator/README.md) | simulated | R2 | fake | `openai4s lab add robots/coppolam__ros_mav_swarm_simulator` |
| [Crazyflow DroneReachPos-v0 (JAX drone simulation)](playground/robots/learnsyslab__crazyflow/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/learnsyslab__crazyflow` |
| [CrazyS Crazyflie 2.0 simulator](playground/robots/gsilano__crazys/README.md) | simulated | R2 | fake | `openai4s lab add robots/gsilano__crazys` |
| [CRL Humanoid ROS Unitree G1 (MuJoCo scene)](playground/robots/catachiii__crl-humanoid-ros/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/catachiii__crl-humanoid-ros` |
| [CS285 obstacles-cs285-v0 (2D navigation)](playground/robots/erfanmhi__deep-reinforcement-learning-cs285-pytorch/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/erfanmhi__deep-reinforcement-learning-cs285-pytorch` |
| [d3il sorting-v0 (MuJoCo Panda sorting)](playground/robots/alrhub__d3il/README.md) | simulated | R0 | fake | `openai4s lab add robots/alrhub__d3il` |
| [dart-env Copy-v0 (algorithmic tape world)](playground/robots/dartenv__dart-env/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/dartenv__dart-env` |
| [DAVE underwater simulation ocean current](playground/robots/field-robotics-lab__dave/README.md) | simulated | R0 | fake | `openai4s lab add robots/field-robotics-lab__dave` |
| [Deep Robotics DR02 AMP locomotion (Isaac Lab training task)](playground/robots/deeproboticslab__rl_training/README.md) | simulated | R0 | fake | `openai4s lab add robots/deeproboticslab__rl_training` |
| [Deep Robotics Lite3 (MuJoCo)](playground/robots/deeproboticslab__deep_robotics_model/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/deeproboticslab__deep_robotics_model` |
| [deep-rl-grasping gripper-env-v0 (simulated grasping)](playground/robots/barisyazici__deep-rl-grasping/README.md) | simulated | R0 | fake | `openai4s lab add robots/barisyazici__deep-rl-grasping` |
| [DeepMimic humanoid MuJoCo environment (reduced fake)](playground/robots/mingfeisun__deepmimic_mujoco/README.md) | simulated | R0 | fake | `openai4s lab add robots/mingfeisun__deepmimic_mujoco` |
| [deformable_gym FloatingMiaGraspInsole-v0 (PyBullet simulation)](playground/robots/dfki-ric__deformable_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/dfki-ric__deformable_gym` |
| [DexArt laptop task (allegro hand + xArm6, Sapien)](playground/robots/kami-code__dexart-release/README.md) | simulated | R0 | fake | `openai4s lab add robots/kami-code__dexart-release` |
| [DexJoCo bimanual assembly (MuJoCo scene)](playground/robots/brave-eai__dexjoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/brave-eai__dexjoco` |
| [DexPoint Allegro relocation (SAPIEN manipulation simulation)](playground/robots/yzqin__dexpoint-release/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/yzqin__dexpoint-release` |
| [DexRobot DexHand021 (Isaac Gym environment)](playground/robots/dexrobot__dexrobot_isaac/README.md) | simulated | R0 | fake | `openai4s lab add robots/dexrobot__dexrobot_isaac` |
| [Dexterous Gym EggHandOver-v0 (two fixed Shadow hands, egg handover)](playground/robots/henrycharlesworth__dexterous-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/henrycharlesworth__dexterous-gym` |
| [DexVerse GraspKettle (floating right Shadow hand, Isaac Lab)](playground/robots/ycyao216__dexverse/README.md) | simulated | R0 | fake | `openai4s lab add robots/ycyao216__dexverse` |
| [DiffTactile box_open tactile simulator (Gymnasium)](playground/robots/genesis-embodied-ai__difftactile/README.md) | simulated | R0 | fake | `openai4s lab add robots/genesis-embodied-ai__difftactile` |
| [Digit v3 box tower of Hanoi (MuJoCo model)](playground/robots/osudrl__humanoid_hanoi/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/osudrl__humanoid_hanoi` |
| [DM Control acrobot (MuJoCo Playground)](playground/robots/google-deepmind__mujoco_playground/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/google-deepmind__mujoco_playground` |
| [DoorGym BLUE door opening (blue-doorenv-v1)](playground/robots/psvl__doorgym/README.md) | simulated | R0 | fake | `openai4s lab add robots/psvl__doorgym` |
| [DRL-Nav AirSim corridor (legacy Gym environment)](playground/robots/bilalkabas__drl-nav/README.md) | simulated | R0 | fake | `openai4s lab add robots/bilalkabas__drl-nav` |
| [DRLoco walker3d walking simulation (walker3d_flat_feet MJCF)](playground/robots/rgalljamov__drloco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/rgalljamov__drloco` |
| [drone_sim SimpleDroneEnv (legacy Gym quadcopter)](playground/robots/suhrudhsarathy__drone_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/suhrudhsarathy__drone_sim` |
| [dronesim CtrlAviary (PyBullet multi-drone simulation)](playground/robots/enac-drones__dronesim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/enac-drones__dronesim` |
| [Dual-arm DLO cable-routing workcell (MuJoCo scene)](playground/robots/muhammad-mahad__dlo-routing-workcell/README.md) | simulated | R0 | fake | `openai4s lab add robots/muhammad-mahad__dlo-routing-workcell` |
| [DuoBench ball_maze (FR3 Duo bimanual manipulation)](playground/robots/robotcontrolstack__duobench/README.md) | simulated | R0 | fake | `openai4s lab add robots/robotcontrolstack__duobench` |
| [Easy DRL Isaac Sim (random_walk, Jetbot, discrete)](playground/robots/makijanus__easy_drl_isaac_sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/makijanus__easy_drl_isaac_sim` |
| [EBiM Benchmark Task 1 cable routing (MuJoCo)](playground/robots/ebim-benchmark__benchmark/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ebim-benchmark__benchmark` |
| [eeUVsim U-CAT AUV simulator](playground/robots/centre-for-biorobotics__eeuvsim_gazebo/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/centre-for-biorobotics__eeuvsim_gazebo` |
| [EgoVLA Humanoid-Base-v0 (Isaac Lab benchmark)](playground/robots/quincy-u__ego_humanoid_manipulation_benchmark/README.md) | simulated | R0 | fake | `openai4s lab add robots/quincy-u__ego_humanoid_manipulation_benchmark` |
| [EngineAI ZqSA01 humanoid (MuJoCo model)](playground/robots/engineai-robotics__engineai_legged_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/engineai-robotics__engineai_legged_gym` |
| [ENPS-DWA social navigation simulator](playground/robots/rgnc__enps_dwa/README.md) | simulated | R0 | fake | `openai4s lab add robots/rgnc__enps_dwa` |
| [Evogym Walker-v0 (soft-robot locomotion)](playground/robots/aisenginn__evogym_data_generation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/aisenginn__evogym_data_generation` |
| [evronix quadruped ROS 2 Gazebo sim2sim](playground/robots/evronix__quadruped_sim2sim/README.md) | simulated | R2 | fake | `openai4s lab add robots/evronix__quadruped_sim2sim` |
| [Factor-World Sawyer nut assembly (Meta-World assembly-v2, simulated)](playground/robots/rlagent__factor-world/README.md) | simulated | R0 | fake | `openai4s lab add robots/rlagent__factor-world` |
| [fancy_gym SimpleReacher-v0 (classic control)](playground/robots/alrhub__fancy_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/alrhub__fancy_gym` |
| [FastSwarmSim lock-step time coordinator](playground/robots/shupx__fastswarmsim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/shupx__fastswarmsim` |
| [FDCL-GWU gym-rotor Quad-v0 (quadrotor low-level control)](playground/robots/fdcl-gwu__gym-rotor/README.md) | simulated | R0 | fake | `openai4s lab add robots/fdcl-gwu__gym-rotor` |
| [FDCL-GWU UAV Gazebo simulator](playground/robots/fdcl-gwu__uav_simulator/README.md) | simulated | R2 | fake | `openai4s lab add robots/fdcl-gwu__uav_simulator` |
| [Fixedwing-Airsim SingleObservation (JSBSim + AirSim)](playground/robots/aos55__fixedwing-airsim/README.md) | simulated | R0 | fake | `openai4s lab add robots/aos55__fixedwing-airsim` |
| [Flatland 2-D simulator](playground/robots/avidbots__flatland/README.md) | simulated | R0 | fake | `openai4s lab add robots/avidbots__flatland` |
| [Fleet-Tools Franka Drake simulation](playground/robots/liruiw__fleet-tools/README.md) | simulated | R0 | fake | `openai4s lab add robots/liruiw__fleet-tools` |
| [Flightmare FlightEnvVec (QuadrotorEnv_v1 simulation)](playground/robots/andykofman__flightmare-reinforcement-learning/README.md) | simulated | R0 | fake | `openai4s lab add robots/andykofman__flightmare-reinforcement-learning` |
| [Flightmare vectorized quadrotor environment](playground/robots/uzh-rpg__flightmare/README.md) | simulated | R0 | fake | `openai4s lab add robots/uzh-rpg__flightmare` |
| [FluidLab Circulation-v0 (indoor air circulation)](playground/robots/zhouxian__fluidlab/README.md) | simulated | R0 | fake | `openai4s lab add robots/zhouxian__fluidlab` |
| [FlyBody fruit fly MuJoCo model](playground/robots/turagalab__flybody/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/turagalab__flybody` |
| [FlyCraft-v0 (fixed-wing UAV velocity vector control)](playground/robots/gongxudong__fly-craft/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/gongxudong__fly-craft` |
| [FlyGym fruitfly (MuJoCo model)](playground/robots/nely-epfl__flygym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nely-epfl__flygym` |
| [Franka Emika Panda MJCF scene (mujoco_panda)](playground/robots/justagist__mujoco_panda/README.md) | simulated | R0 | fake | `openai4s lab add robots/justagist__mujoco_panda` |
| [Franka Panda bimanual MuJoCo scene](playground/robots/vikashplus__franka_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vikashplus__franka_sim` |
| [Franka Panda pick-and-place scene (panda_mujoco_gym)](playground/robots/zichunxx__panda_mujoco_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/zichunxx__panda_mujoco_gym` |
| [FurnitureBench FurnitureSim-v0 (Isaac Gym)](playground/robots/clvrai__furniture-bench/README.md) | simulated | R0 | fake | `openai4s lab add robots/clvrai__furniture-bench` |
| [Galaxea R1Base-v0 bimanual manipulation (Sapien)](playground/robots/opengalaxea__galaxeamanipsim/README.md) | simulated | R0 | fake | `openai4s lab add robots/opengalaxea__galaxeamanipsim` |
| [Gazebo Gymnasium CartPole-v0](playground/robots/cursedrock17__gazebo_gymnasium/README.md) | simulated | R0 | fake | `openai4s lab add robots/cursedrock17__gazebo_gymnasium` |
| [GDR2 Docker/ROS 2 point-mass environment](playground/robots/jacopopan__gymnasium-docker-ros2/README.md) | simulated | R0 | fake | `openai4s lab add robots/jacopopan__gymnasium-docker-ros2` |
| [Genesis Humanoid RL (Unitree G1 walking environment)](playground/robots/jkoba0512__genesis_humanoid_rl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jkoba0512__genesis_humanoid_rl` |
| [GenesisLab Unitree G1 human velocity (flat)](playground/robots/renforce-dynamics__genesislab/README.md) | simulated | R0 | fake | `openai4s lab add robots/renforce-dynamics__genesislab` |
| [Gibson AntNavigateEnv (PyBullet ant navigation)](playground/robots/stanfordvl__gibsonenv/README.md) | simulated | R0 | fake | `openai4s lab add robots/stanfordvl__gibsonenv` |
| [Google Research Football (GFootball simple115)](playground/robots/google-research__football/README.md) | simulated | R0 | fake | `openai4s lab add robots/google-research__football` |
| [Grip PickAndPlaceEnvironment (pybullet)](playground/robots/dyson-ai__grip/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/dyson-ai__grip` |
| [GSWorld RealFr3-v1 (empty scene, FR3 UMI)](playground/robots/luccachiang__gsworld/README.md) | simulated | R0 | fake | `openai4s lab add robots/luccachiang__gsworld` |
| [Gym AGX BendWire-v0 (deformable linear object)](playground/robots/ritalaezza__gym-agx/README.md) | simulated | R0 | fake | `openai4s lab add robots/ritalaezza__gym-agx` |
| [Gym Aloha bimanual insertion (AlohaInsertion-v0)](playground/robots/abrar2652__imitation-learning-aloha/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/abrar2652__imitation-learning-aloha` |
| [Gym line follower (PyBullet line-following simulator)](playground/robots/nplan__gym-line-follower/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nplan__gym-line-follower` |
| [Gym Trading Env TradingEnv](playground/robots/clementperroud__gym-trading-env/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/clementperroud__gym-trading-env` |
| [gym-aloha ALOHA bimanual simulation (AlohaInsertion-v0)](playground/gym-aloha/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/huggingface__gym-aloha` |
| [gym-dart DartCartPole-v0 (DART cart-pole)](playground/robots/dartsim__gym-dart/README.md) | simulated | R0 | fake | `openai4s lab add robots/dartsim__gym-dart` |
| [Gym-Duckietown MultiMap-v0 (two-map camera simulator)](playground/robots/duckietown__gym-duckietown/README.md) | simulated | R0 | fake | `openai4s lab add robots/duckietown__gym-duckietown` |
| [gym-fx backtrader trading environment](playground/robots/harveybc__gym-fx/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/harveybc__gym-fx` |
| [gym-games NChain-v1 (exploration chain)](playground/robots/qlan3__gym-games/README.md) | simulated | R0 | fake | `openai4s lab add robots/qlan3__gym-games` |
| [gym-gazebo GazeboCircuitTurtlebotLidar-v0](playground/robots/erlerobot__gym-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/erlerobot__gym-gazebo` |
| [Gym-Gazebo-Sim CartpoleEnv-v0](playground/robots/enph353__gym-gazebo-sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/enph353__gym-gazebo-sim` |
| [gym-gazebo2 MARA simulated arm](playground/robots/acutronicrobotics__gym-gazebo2/README.md) | simulated | R2 | fake | `openai4s lab add robots/acutronicrobotics__gym-gazebo2` |
| [gym-ignition CartPoleDiscreteBalancing-Gazebo-v0](playground/robots/robotology-legacy__gym-ignition/README.md) | simulated | R0 | fake | `openai4s lab add robots/robotology-legacy__gym-ignition` |
| [gym-marl-reconnaissance ReconArena (recon-arena-v0)](playground/robots/jacopopan__gym-marl-reconnaissance/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jacopopan__gym-marl-reconnaissance` |
| [gym-maze maze-v0 (5x5 sample maze)](playground/robots/mattchantk__gym-maze/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mattchantk__gym-maze` |
| [gym-muller_brown discrete Muller-Brown potential](playground/gym-muller_brown/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/jjgoings__gym-muller_brown` |
| [gym-navigation NavigationTrack-v0 (2-D navigation simulation)](playground/robots/nickgeramanis__gym-navigation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nickgeramanis__gym-navigation` |
| [gym-panda PandaEnv (PyBullet grasping)](playground/robots/mahyaret__gym-panda/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mahyaret__gym-panda` |
| [gym-panda-reach panda-reach-v0 (PyBullet)](playground/robots/mcarfagno__gym-panda-reach/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mcarfagno__gym-panda-reach` |
| [gym-pusht PushT 2D manipulation simulation (PushT-v0)](playground/gym-pusht/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/huggingface__gym-pusht` |
| [gym-pybullet-drones CtrlAviary (ctrl-aviary-v0)](playground/robots/learnsyslab__gym-pybullet-drones/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/learnsyslab__gym-pybullet-drones` |
| [gym-quadruped MuJoCo quadruped locomotion environment](playground/robots/iit-dlslab__gym-quadruped/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/iit-dlslab__gym-quadruped` |
| [gym-rotor-modularrl Quad-v0 (quadrotor simulation)](playground/robots/fdcl-gwu__gym-rotor-modularrl/README.md) | simulated | R0 | fake | `openai4s lab add robots/fdcl-gwu__gym-rotor-modularrl` |
| [gym-simplegrid SimpleGrid-4x4-v0 (grid world, simulated)](playground/robots/damat-le__gym-simplegrid/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/damat-le__gym-simplegrid` |
| [gym-softrobot OctoMuscleCrawl-v0 (eight-arm soft crawler)](playground/robots/skim0119__gym-softrobot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/skim0119__gym-softrobot` |
| [gym-ur5: UR5 robot with Jaco hand in CoppeliaSim](playground/gym-ur5/README.md) | simulated | R0 | fake | `openai4s lab add robots/pnnayyeri__gym-ur5` |
| [gym_av_aloha cube-transfer-v1 (MuJoCo ALOHA simulation)](playground/robots/soltanilara__gym_av_aloha/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/soltanilara__gym_av_aloha` |
| [gym_fastsim kitchen-v1 (wheeled robot navigation)](playground/robots/kadhyo__wheeledrobotsimulations/README.md) | simulated | R0 | fake | `openai4s lab add robots/kadhyo__wheeledrobotsimulations` |
| [gym_multirotor QuadrotorPlusHoverEnv-v0 (MuJoCo quadrotor)](playground/robots/adipandas__gym_multirotor/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/adipandas__gym_multirotor` |
| [gym_px4 PX4 Gazebo SITL environment](playground/robots/benykoz__gym_px4/README.md) | simulated | R2 | fake | `openai4s lab add robots/benykoz__gym_px4` |
| [GymFC gymfc_nf-step-v1 flight-control environment](playground/robots/wil3__gymfc/README.md) | simulated | R0 | fake | `openai4s lab add robots/wil3__gymfc` |
| [Gymnasium CartPole-v1 (classic control)](playground/gymnasium/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__gymnasium` |
| [Gymnasium Super Mario Bros. (NES emulator)](playground/robots/kautenja__gym-super-mario-bros/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/kautenja__gym-super-mario-bros` |
| [Gymnasium-Robotics FetchSlide-v4 (Fetch mobile manipulator)](playground/robots/farama-foundation__gymnasium-robotics/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__gymnasium-robotics` |
| [Habitat-Lab point-navigation Gym environment](playground/robots/facebookresearch__habitat-lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/facebookresearch__habitat-lab` |
| [HECTOR humanoid Gazebo simulation](playground/robots/drcl-usc__hector_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/drcl-usc__hector_simulation` |
| [Hello Robot Stretch (MuJoCo simulation)](playground/robots/hello-robot__stretch_mujoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hello-robot__stretch_mujoco` |
| [HighwayEnv highway-v0 (farama-foundation/highwayenv)](playground/robots/farama-foundation__highwayenv/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__highwayenv` |
| [HimLoco Unitree Go2 velocity (Isaac Lab simulation)](playground/robots/isaaczh__himloco_lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/isaaczh__himloco_lab` |
| [HoME Home-v0 household simulator](playground/robots/ml-lab__home-platform/README.md) | simulated | R0 | fake | `openai4s lab add robots/ml-lab__home-platform` |
| [homestri-ur5e-rl BaseRobot-v0 (MuJoCo simulation)](playground/robots/ian-chuang__homestri-ur5e-rl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ian-chuang__homestri-ur5e-rl` |
| [House3D RoomNav (discrete actions)](playground/robots/facebookresearch__house3d/README.md) | simulated | R0 | fake | `openai4s lab add robots/facebookresearch__house3d` |
| [Humanoid AMP (Isaac Lab DirectRLEnv, dance task)](playground/robots/linden713__humanoid_amp/README.md) | simulated | R0 | fake | `openai4s lab add robots/linden713__humanoid_amp` |
| [HumanoidBench H1 stand (h1-stand-v0)](playground/robots/carlosferrazza__humanoid-bench/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/carlosferrazza__humanoid-bench` |
| [HumanoidGen blocks_stack_easy (ManiSkill table task)](playground/robots/telehuman__humanoidgen/README.md) | simulated | R0 | fake | `openai4s lab add robots/telehuman__humanoidgen` |
| [HumanoidToolBench G1BallMove-L0-S (MuJoCo G1 tool-use simulation)](playground/robots/snu-pi__humanoidtoolbench/README.md) | simulated | R0 | fake | `openai4s lab add robots/snu-pi__humanoidtoolbench` |
| [ICRA RoboMaster AI Challenge simulator](playground/robots/yizhengzhang1__robomaster-simulator/README.md) | simulated | R2 | fake | `openai4s lab add robots/yizhengzhang1__robomaster-simulator` |
| [IKEA Furniture Assembly IKEASawyer-v0 (Gym simulation, simulated)](playground/robots/clvrai__furniture/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/clvrai__furniture` |
| [InternUtopia Gymnasium environment (Isaac Sim)](playground/robots/internrobotics__internutopia/README.md) | simulated | R0 | fake | `openai4s lab add robots/internrobotics__internutopia` |
| [Isaac Drone Racer (Isaac Lab Gymnasium environment)](playground/robots/kousheekc__isaac_drone_racer/README.md) | simulated | R0 | fake | `openai4s lab add robots/kousheekc__isaac_drone_racer` |
| [Isaac Gym Ant (simulated)](playground/robots/isaac-sim__isaacgymenvs/README.md) | simulated | R0 | fake | `openai4s lab add robots/isaac-sim__isaacgymenvs` |
| [Isaac Lab ANYmal D blind flat (Isaac-Quadruped-AnymalD-Blind-Flat-v0)](playground/robots/felipemohr__isaaclab-quadruped-tasks/README.md) | simulated | R0 | fake | `openai4s lab add robots/felipemohr__isaaclab-quadruped-tasks` |
| [Isaac Lab Extreme Parkour teacher task (Unitree Go2)](playground/robots/cai23sbp__isaaclab_parkour/README.md) | simulated | R0 | fake | `openai4s lab add robots/cai23sbp__isaaclab_parkour` |
| [Isaac Lab Flamingo velocity flat constraint task](playground/robots/jaykorea__isaac-rl-two-wheel-legged-bot/README.md) | simulated | R0 | fake | `openai4s lab add robots/jaykorea__isaac-rl-two-wheel-legged-bot` |
| [Isaac Lab Locomotion-Go2-Flat quadruped locomotion task](playground/robots/iit-dlslab__basic-locomotion-isaaclab/README.md) | simulated | R0 | fake | `openai4s lab add robots/iit-dlslab__basic-locomotion-isaaclab` |
| [Isaac Lab-Arena (Isaac Lab manager-based Gymnasium environment)](playground/robots/isaac-sim__isaaclab-arena/README.md) | simulated | R0 | fake | `openai4s lab add robots/isaac-sim__isaaclab-arena` |
| [Itomori Navigation2D UAV environment](playground/robots/gustavo-moura__itomori/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/gustavo-moura__itomori` |
| [JEPLO Unitree Go2 locomotion (Isaac Lab)](playground/robots/asig-x__jeplo/README.md) | simulated | R0 | fake | `openai4s lab add robots/asig-x__jeplo` |
| [Jiminy CartPole (gym_jiminy)](playground/robots/duburcqa__jiminy/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/duburcqa__jiminy` |
| [JSBGym Cessna 172 heading-control environment (FlightGear disabled)](playground/robots/sryu1__jsbgym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/sryu1__jsbgym` |
| [JVRC1 humanoid (MuJoCo)](playground/robots/isri-aist__jvrc_mj_description/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/isri-aist__jvrc_mj_description` |
| [JVRC1 humanoid scene (MuJoCo world)](playground/robots/rohanpsingh__learninghumanoidwalking/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/rohanpsingh__learninghumanoidwalking` |
| [K-Bot feet-only flat terrain scene (MuJoCo)](playground/robots/kscalelabs__mujoco_playground/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/kscalelabs__mujoco_playground` |
| [K-Bot V2 feet (MuJoCo simulation)](playground/robots/kscalelabs__kbot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/kscalelabs__kbot` |
| [K-Scale Stompy humanoid (MJCF model)](playground/robots/kscalelabs__ksim-legacy/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/kscalelabs__ksim-legacy` |
| [KinDER RBY1A mobile manipulator (MuJoCo model)](playground/robots/princeton-robot-planning-and-learning__kindergarden/README.md) | simulated | R0 | fake | `openai4s lab add robots/princeton-robot-planning-and-learning__kindergarden` |
| [Kinova Gen3 Reach in Isaac Lab (Gen3-Reach-v0)](playground/robots/louislelay__kinova_isaaclab_sim2real/README.md) | simulated | R0 | fake | `openai4s lab add robots/louislelay__kinova_isaaclab_sim2real` |
| [Kinova j2s7s300 grasping environment (kinovagripper-v0)](playground/robots/osurobotics__kinovagrasping/README.md) | simulated | R0 | fake | `openai4s lab add robots/osurobotics__kinovagrasping` |
| [KitchenShift kitchen-v0 (MuJoCo Franka kitchen)](playground/robots/etaoxing__kitchen-shift/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/etaoxing__kitchen-shift` |
| [KUKA LBR iiwa 7 R800 (MuJoCo MJCF)](playground/robots/liuskywalkerjskd__mujoco_iiwa7_r800/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/liuskywalkerjskd__mujoco_iiwa7_r800` |
| [learn2walk MimicWalker3d-v0 (MuJoCo biped)](playground/robots/rgalljamov__learn2walk/README.md) | simulated | R0 | fake | `openai4s lab add robots/rgalljamov__learn2walk` |
| [LeCasa SO101 arm (MuJoCo)](playground/robots/sanan222__lecasa/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/sanan222__lecasa` |
| [LeggedRLLab cross-embodied G1+Go2 flat locomotion (Isaac Lab)](playground/robots/zihanwang0422__legged_rl_lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/zihanwang0422__legged_rl_lab` |
| [LeibnizGym TriFinger IsaacGym environment](playground/robots/pairlab__leibnizgym/README.md) | simulated | R0 | fake | `openai4s lab add robots/pairlab__leibnizgym` |
| [LeIsaac SO101 PickOrange Direct (Isaac Lab simulation)](playground/robots/lightwheelai__leisaac/README.md) | simulated | R0 | fake | `openai4s lab add robots/lightwheelai__leisaac` |
| [LeRobot humanoid bipedal platform (MuJoCo simulation)](playground/robots/huggingface__lerobot-humanoid/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/huggingface__lerobot-humanoid` |
| [LeRobot MuJoCo tutorial OMY robot scene](playground/robots/jeongeun980906__lerobot-mujoco-tutorial/README.md) | simulated | R0 | fake | `openai4s lab add robots/jeongeun980906__lerobot-mujoco-tutorial` |
| [LeRobot SO-101 teleoperation in Isaac Lab: Rock-A-Stack Simple](playground/robots/liorbenhorin__lerobot_so101_teleop/README.md) | simulated | R0 | fake | `openai4s lab add robots/liorbenhorin__lerobot_so101_teleop` |
| [LIBERO coffee-table manipulation environment](playground/robots/huggingface__lerobot-libero/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/huggingface__lerobot-libero` |
| [LIBERO OffScreenRenderEnv tabletop manipulation](playground/robots/lifelong-robot-learning__libero/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/lifelong-robot-learning__libero` |
| [LimX HU_D03 humanoid (MuJoCo simulation)](playground/robots/limxdynamics__humanoid-mujoco-sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/limxdynamics__humanoid-mujoco-sim` |
| [LimX HU_D03 humanoid description (MuJoCo)](playground/robots/limxdynamics__humanoid-description/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/limxdynamics__humanoid-description` |
| [LocoMuJoCo LocoMujoco (Atlas humanoid)](playground/robots/robfiras__loco-mujoco/README.md) | simulated | R0 | fake | `openai4s lab add robots/robfiras__loco-mujoco` |
| [Lucky Robots G1 pick-and-place scene (MuJoCo model)](playground/robots/luckyrobots__g1-manipulation-challenge/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/luckyrobots__g1-manipulation-challenge` |
| [LW-BenchHub Robocasa-Rl-G1LiftObjStateRL (Unitree G1 cube lift)](playground/robots/lightwheelai__lw-benchhub/README.md) | simulated | R0 | fake | `openai4s lab add robots/lightwheelai__lw-benchhub` |
| [MagBotSim state-based push-box environment](playground/robots/ubi-coro__magbotsim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ubi-coro__magbotsim` |
| [MAML-RL TabularMDP-v0 (tabular MDP)](playground/robots/navneet-nmk__hierarchical-meta-reinforcement-learning/README.md) | simulated | R0 | fake | `openai4s lab add robots/navneet-nmk__hierarchical-meta-reinforcement-learning` |
| [MAMuJoCo coupled half-cheetah world (MuJoCo)](playground/robots/schroederdewitt__multiagent_mujoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/schroederdewitt__multiagent_mujoco` |
| [ManipArena-Sim (Isaac Lab / IsaacLab-Arena bimanual simulation)](playground/robots/maniparena__maniparena-sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/maniparena__maniparena-sim` |
| [manipulator-learning Panda Play insert tray (PyBullet simulation)](playground/robots/utiasstars__manipulator-learning/README.md) | simulated | R1 | fake | `openai4s lab add robots/utiasstars__manipulator-learning` |
| [manipulator-mujoco Aubo i5 + AG95 (Gymnasium)](playground/robots/ian-chuang__manipulator-mujoco/README.md) | simulated | R1 | fake, real simulator | `openai4s lab add robots/ian-chuang__manipulator-mujoco` |
| [ManiSkill ArrayCan-v1 (can arraying)](playground/robots/chanjin926__prompt2pose/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/chanjin926__prompt2pose` |
| [ManiSkill legacy OpenCabinetDoor-v0 (simulated)](playground/robots/haosulab__maniskill-legacy/README.md) | simulated | R0 | fake | `openai4s lab add robots/haosulab__maniskill-legacy` |
| [ManiSkill TriFingerRotateCubeLevel0-v1 (simulated)](playground/robots/mani-skill__maniskill/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mani-skill__maniskill` |
| [ManiSkill-ViTac 2024 peg insertion (Gymnasium)](playground/robots/callmeray__maniskill-vitac2024/README.md) | simulated | R0 | fake | `openai4s lab add robots/callmeray__maniskill-vitac2024` |
| [ManiSkill-ViTac 2025 Track 1 peg insertion (tactile-vision simulation)](playground/robots/chuanyune__maniskill-vitac2025/README.md) | simulated | R0 | fake | `openai4s lab add robots/chuanyune__maniskill-vitac2025` |
| [mano_pybullet HandLiftEnv-v1 (PyBullet MANO hand lifting an object)](playground/robots/ikalevatykh__mano_pybullet/README.md) | simulated | R0 | fake | `openai4s lab add robots/ikalevatykh__mano_pybullet` |
| [map_simulator ROS 2 2-D simulator](playground/robots/okermorgant__map_simulator/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/okermorgant__map_simulator` |
| [Mars Explorer v0.1 (grid-world exploration)](playground/robots/dimikout3__marsexplorer/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/dimikout3__marsexplorer` |
| [Matterix Test Beakers Franka (Isaac Lab simulation)](playground/labs/accelerationconsortium__matterix/README.md) | simulated | R0 | fake | `openai4s lab add labs/accelerationconsortium__matterix` |
| [ME5413 Gazebo course world](playground/robots/nus-advanced-robotics-centre__me5413_final_project/README.md) | simulated | R0 | fake | `openai4s lab add robots/nus-advanced-robotics-centre__me5413_final_project` |
| [Meta-World assembly through the metaworld2gym wrapper (simulated)](playground/robots/zibindong__metaworld2gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/zibindong__metaworld2gym` |
| [Meta-World assembly-v3 (Sawyer nut assembly, simulated)](playground/robots/farama-foundation__metaworld/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__metaworld` |
| [MetaDrive driving simulator (Gymnasium environment)](playground/robots/metadriverse__metadrive/README.md) | simulated | R0 | fake | `openai4s lab add robots/metadriverse__metadrive` |
| [MetaGym Bandits (bandits-v0)](playground/robots/paddlepaddle__metagym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/paddlepaddle__metagym` |
| [MetaIsaacGrasp AIR-v0-Data (Isaac Lab manager-based environment)](playground/robots/yitianshi__metaisaacgrasp/README.md) | simulated | R0 | fake | `openai4s lab add robots/yitianshi__metaisaacgrasp` |
| [MIKASA-Robo BunchOfColors3-v0 (memory manipulation simulation)](playground/robots/cognitiveaisystems__mikasa-robo/README.md) | simulated | R0 | fake | `openai4s lab add robots/cognitiveaisystems__mikasa-robo` |
| [MiniGrid BlockedUnlockPickup (MiniGrid-BlockedUnlockPickup-v0)](playground/robots/farama-foundation__minigrid/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__minigrid` |
| [MiniWorld Maze (gymnasium simulation)](playground/robots/maximecb__gym-miniworld/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/maximecb__gym-miniworld` |
| [mjlab manipulation Droid (MuJoCo simulation)](playground/robots/omarrayyann__mjlab_manipulation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/omarrayyann__mjlab_manipulation` |
| [MJRL swimmer (MuJoCo model)](playground/robots/aravindr93__mjrl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/aravindr93__mjrl` |
| [MMK2 mobile manipulator floor scene (MuJoCo)](playground/robots/tatp-233__discoverse/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tatp-233__discoverse` |
| [MO-Gymnasium FishWood (fishwood-v0)](playground/robots/farama-foundation__mo-gymnasium/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__mo-gymnasium` |
| [MoDeSuite MoDe-Spot-Bend-v0 (simulated Spot mobile manipulator)](playground/robots/carolzyy__modesuite/README.md) | simulated | R0 | fake | `openai4s lab add robots/carolzyy__modesuite` |
| [molecule-v0 molecular editing environment](playground/labs/kagisokgwahla__capstone-molecule-environment/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/kagisokgwahla__capstone-molecule-environment` |
| [MolmoSpaces GymEnv (Franka pick, simulated)](playground/robots/allenai__molmospaces/README.md) | simulated | R0 | fake | `openai4s lab add robots/allenai__molmospaces` |
| [MRS FlightForge simulator endpoint](playground/robots/ctu-mrs__mrs_uav_flightforge_simulator/README.md) | simulated | R0 | fake | `openai4s lab add robots/ctu-mrs__mrs_uav_flightforge_simulator` |
| [muarm Franka Panda pick-and-place (MuJoCo)](playground/robots/zihanwang0422__muarm/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/zihanwang0422__muarm` |
| [MuJoCo MPC Free-Floating Fingers (simulation)](playground/robots/google-deepmind__mujoco_mpc/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/google-deepmind__mujoco_mpc` |
| [MuJoCo multi-drone gym HoverAviary (single-drone hover)](playground/robots/tau-intelligence__mujoco-drones-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tau-intelligence__mujoco-drones-gym` |
| [MuJoCo planar reach (two-link arm)](playground/robots/ussoftware1__mujoco-planar-reach-rl-demo/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ussoftware1__mujoco-planar-reach-rl-demo` |
| [MuJoCo ROS simulator](playground/robots/ubi-agni__mujoco_ros_pkgs/README.md) | simulated | R0 | fake | `openai4s lab add robots/ubi-agni__mujoco_ros_pkgs` |
| [MuJoCo UR5 + gripper Grasper-v0 (simulation)](playground/robots/pauldanielml__mujoco_rl_ur5/README.md) | simulated | R0 | fake | `openai4s lab add robots/pauldanielml__mujoco_rl_ur5` |
| [MuJoCo Worldgen particle (MuJoCo simulation)](playground/robots/openai__mujoco-worldgen/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/openai__mujoco-worldgen` |
| [MuJoCo-LiDAR Unitree G1 scene (MuJoCo model)](playground/robots/discoverse-dev__mujoco-lidar/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/discoverse-dev__mujoco-lidar` |
| [mujoco_sim UR5e peg-in-hole (ur5ePegInHoleGymEnv_easy-v0)](playground/robots/fmdazhar__mujoco_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/fmdazhar__mujoco_sim` |
| [Multi-robot TurtleBot3 Gazebo/Nav stack](playground/robots/mortezaaliyari__multi-robot-gazebo-navistack/README.md) | simulated | R2 | fake | `openai4s lab add robots/mortezaaliyari__multi-robot-gazebo-navistack` |
| [multipanda_ros2 dual Panda MuJoCo scene](playground/robots/tenfoldpaper__multipanda_ros2/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/tenfoldpaper__multipanda_ros2` |
| [Multiworld GoalGridworld-v0 (10 x 10 goal grid)](playground/robots/vitchyr__multiworld/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vitchyr__multiworld` |
| [MuscleMimic MyoBimanualArm (MuJoCo model)](playground/robots/amathislab__musclemimic_models/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/amathislab__musclemimic_models` |
| [MuscleMimic MyoFullBody (MuJoCo muscle-actuated humanoid)](playground/robots/amathislab__musclemimic/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/amathislab__musclemimic` |
| [MyoSuite Baoding balls (myoChallengeBaodingP1-v1)](playground/robots/myohub__myosuite/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/myohub__myosuite` |
| [nav-gym NavGym-v0 navigation simulator](playground/robots/leekwoon__nav-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/leekwoon__nav-gym` |
| [nav-suite depth navigation (Anymal D, Isaac Lab)](playground/robots/leggedrobotics__nav-suite/README.md) | simulated | R0 | fake | `openai4s lab add robots/leggedrobotics__nav-suite` |
| [NaVILA-Bench go2_matterport_vision (Isaac Lab / Isaac Sim 4.1 target)](playground/robots/yang-zj1026__navila-bench/README.md) | simulated | R0 | fake | `openai4s lab add robots/yang-zj1026__navila-bench` |
| [NEBULA SceneManipulation-v1 (Fetch manipulation scene)](playground/robots/jerrypeng0201__nebula/README.md) | simulated | R0 | fake | `openai4s lab add robots/jerrypeng0201__nebula` |
| [nes-py NES environment](playground/robots/kautenja__nes-py/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/kautenja__nes-py` |
| [Noetix N2 humanoid, 18-DoF MuJoCo model](playground/robots/noetix-robotics__noetix_n2_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/noetix-robotics__noetix_n2_gym` |
| [NSMR Nsmr-v1 (2D mobile robot navigation simulator)](playground/robots/jumpei-arima__navigation_simulator_for_mobile_robot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jumpei-arima__navigation_simulator_for_mobile_robot` |
| [OCBench block-cpu-single-task1-v0 (MuJoCo UR5e cube manipulation)](playground/robots/seohongpark__ocbench/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/seohongpark__ocbench` |
| [OceanScale ROVEnv (GPU-batched station keeping)](playground/robots/oceanworldlabs__oceanscale/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/oceanworldlabs__oceanscale` |
| [OmniIsaacGymEnvs Cartpole (Isaac Sim 4.0 vectorised RL environment)](playground/robots/isaac-sim__omniisaacgymenvs/README.md) | simulated | R0 | fake | `openai4s lab add robots/isaac-sim__omniisaacgymenvs` |
| [OmniRobot Gym environment (in-process simulator)](playground/robots/araffin__robotics-rl-srl/README.md) | simulated | R0 | fake | `openai4s lab add robots/araffin__robotics-rl-srl` |
| [OopsieVerse DamageableCloseDrawer (RoboCasa / MuJoCo)](playground/robots/ut-austin-robin__oopsieverse/README.md) | simulated | R0 | fake | `openai4s lab add robots/ut-austin-robin__oopsieverse` |
| [Open Duck Mini v2 (BDX_env humanoid MuJoCo environment)](playground/robots/apirrone__open_duck_mini/README.md) | simulated | R0 | fake | `openai4s lab add robots/apirrone__open_duck_mini` |
| [Open Duck Mini V2 (MuJoCo rough terrain, backlash)](playground/robots/apirrone__open_duck_playground/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/apirrone__open_duck_playground` |
| [OpenAI gym-compete run-to-goal-ants-v0 (two ants)](playground/robots/openai__multiagent-competition/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__multiagent-competition` |
| [OpenAI Multi-Agent Emergence Environments Base (MuJoCo)](playground/robots/openai__multi-agent-emergence-environments/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__multi-agent-emergence-environments` |
| [OpenAI Multi-Agent Particle Environment (simple world)](playground/robots/openai__multiagent-particle-envs/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/openai__multiagent-particle-envs` |
| [OpenAI Robogym ShadowHand (MuJoCo model)](playground/robots/openai__robogym/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__robogym` |
| [OpenAI RoboSumo Ant-vs-Ant (two-agent MuJoCo sumo)](playground/robots/openai__robosumo/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__robosumo` |
| [OpenArm PickCube-v1 (ManiSkill/SAPIEN)](playground/robots/enactic__openarm_maniskill_simulation/README.md) | simulated | R0 | fake | `openai4s lab add robots/enactic__openarm_maniskill_simulation` |
| [OpenArm unimanual reach (Isaac Lab)](playground/robots/enactic__openarm_isaac_lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/enactic__openarm_isaac_lab` |
| [OpenArm v1 bimanual scene (MuJoCo)](playground/robots/enactic__openarm_mujoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/enactic__openarm_mujoco` |
| [OpenArm v2 unscrew scene (MuJoCo)](playground/robots/manas-arumalla__openarm-control/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/manas-arumalla__openarm-control` |
| [openquadruped spot_mini_mini SpotMicroEnv-v0 (PyBullet quadruped)](playground/robots/openquadruped__spot_mini_mini/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/openquadruped__spot_mini_mini` |
| [OT-2 pipetting-robot digital twin (OT2Env)](playground/labs/norlovs__ot2-robotics-cv-control/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/norlovs__ot2-robotics-cv-control` |
| [Pai 12-DoF humanoid (MuJoCo simulation)](playground/robots/peterxjerk__livelybot_rl_control/README.md) | simulated | R1 | fake | `openai4s lab add robots/peterxjerk__livelybot_rl_control` |
| [panda-gym PandaReach-v3 (PyBullet)](playground/robots/qgallouedec__panda-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/qgallouedec__panda-gym` |
| [panda_chemistry_gym Capping-v1 (PyBullet Franka Panda)](playground/labs/cooper-group-uol-robotics__panda_chemistry_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/cooper-group-uol-robotics__panda_chemistry_gym` |
| [pc-gym CSTR process-control environment](playground/labs/maximilianb2__pc-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add labs/maximilianb2__pc-gym` |
| [Phoenix Drone Simulation DroneHoverSimpleEnv-v0](playground/robots/svengronauer__phoenix-drone-simulation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/svengronauer__phoenix-drone-simulation` |
| [Planning Multi-Robot Gym](playground/robots/riiswa__planning-multi-robot-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/riiswa__planning-multi-robot-gym` |
| [PlasticineLab Move-v1 (soft-body manipulation benchmark)](playground/robots/hzaskywalker__plasticinelab/README.md) | simulated | R0 | fake | `openai4s lab add robots/hzaskywalker__plasticinelab` |
| [PNDbotics Adam-Lite humanoid (MuJoCo scene)](playground/robots/pndbotics__pnd_mujoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/pndbotics__pnd_mujoco` |
| [pocketxjl humanoid legged MuJoCo model](playground/robots/pocketxjl__humanoid-control/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/pocketxjl__humanoid-control` |
| [Pointfoot blind flat locomotion task (Isaac Lab / Isaac Sim)](playground/robots/andy-xiong6__bipedal_locomotion_isaaclab/README.md) | simulated | R0 | fake | `openai4s lab add robots/andy-xiong6__bipedal_locomotion_isaaclab` |
| [PokeGym Pokemon Red (Gymnasium environment)](playground/robots/pufferai__pokegym/README.md) | simulated | R0 | fake | `openai4s lab add robots/pufferai__pokegym` |
| [Project AirSim drone-landing environment](playground/robots/iamaisim__projectairsim/README.md) | simulated | R0 | fake | `openai4s lab add robots/iamaisim__projectairsim` |
| [PyBullet Gymperium inverted pendulum (InvertedPendulumPyBulletEnv-v0)](playground/robots/benelot__pybullet-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/benelot__pybullet-gym` |
| [PyBullet iCubReach-v0 (iCub reach simulation)](playground/robots/hsp-iit__pybullet-robot-envs/README.md) | simulated | R0 | fake | `openai4s lab add robots/hsp-iit__pybullet-robot-envs` |
| [PyBullet UR5 peg-in-hole Gymnasium environment](playground/robots/leesweqq__drl_peg-in-hole_ur5/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/leesweqq__drl_peg-in-hole_ur5` |
| [Pybullet-Gym-Drone DroneNavigation-v0](playground/robots/hyqshr__pybullet-gym-drones/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hyqshr__pybullet-gym-drones` |
| [pybullet_multigoal_gym KukaBlockStack (parallel jaw, sparse reward)](playground/robots/ianyangchina__pybullet_multigoal_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ianyangchina__pybullet_multigoal_gym` |
| [PyFlyt QuadX Hover (Gymnasium environment)](playground/robots/jjshoots__pyflyt/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jjshoots__pyflyt` |
| [PyRoboSim world simulator](playground/robots/sea-bass__pyrobosim/README.md) | simulated | R1 | fake, real simulator | `openai4s lab add robots/sea-bass__pyrobosim` |
| [quad_sim indoor quadcopter simulation](playground/robots/rumaisaabdulhai__quad_sim/README.md) | simulated | R1 | fake | `openai4s lab add robots/rumaisaabdulhai__quad_sim` |
| [Quadgym QuadrotorStabilizeAttitude-MotorCommands-v0](playground/robots/ngc92__quadgym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ngc92__quadgym` |
| [QuadrotorEnvironment quadrotor simulator](playground/robots/ernestum__quadrotorenvironment/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ernestum__quadrotorenvironment` |
| [racecar_gym single-agent race environment](playground/robots/axelbr__racecar_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/axelbr__racecar_gym` |
| [RacingBotEnv-v0 (ROS 2 Gazebo racing simulation)](playground/robots/saqib736__ros2-reinforcement-learning/README.md) | simulated | R2 | fake | `openai4s lab add robots/saqib736__ros2-reinforcement-learning` |
| [Ravens PyBullet manipulation environment](playground/robots/google-research__ravens/README.md) | simulated | R0 | fake | `openai4s lab add robots/google-research__ravens` |
| [Ravens Visual Foresight (PyBullet rearrangement benchmark)](playground/robots/chirikjianlab__ravens_visual_foresight/README.md) | simulated | R0 | fake | `openai4s lab add robots/chirikjianlab__ravens_visual_foresight` |
| [REALRobot2020 Kuka iiwa tabletop (PyBullet simulation)](playground/robots/aicrowd__real_robots/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/aicrowd__real_robots` |
| [Rex-gym RexWalk-v0 (quadruped walk simulation)](playground/robots/nicrusso7__rex-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nicrusso7__rex-gym` |
| [rl-arch-assembly StackingTask (simulated UR10 placing)](playground/robots/b4be1__rl-arch-assembly/README.md) | simulated | R1 | fake | `openai4s lab add robots/b4be1__rl-arch-assembly` |
| [rl_rvo_nav multi-robot navigation (mrnav-v1)](playground/robots/hanruihua__rl_rvo_nav/README.md) | simulated | R0 | fake | `openai4s lab add robots/hanruihua__rl_rvo_nav` |
| [RLBench reach_target (state observations)](playground/robots/stepjam__rlbench/README.md) | simulated | R0 | fake | `openai4s lab add robots/stepjam__rlbench` |
| [RLRoverLab AAU Rover navigation (Isaac Lab)](playground/robots/abmorobotics__rlroverlab/README.md) | simulated | R0 | fake | `openai4s lab add robots/abmorobotics__rlroverlab` |
| [ROBEL DClaw pose (DClawPoseFixed-v0)](playground/robots/google-research__robel/README.md) | simulated | R0 | fake | `openai4s lab add robots/google-research__robel` |
| [robo-gym ExampleEnvSim-v0 (Gymnasium simulation wrapper)](playground/robots/jr-robotics__robo-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/jr-robotics__robo-gym` |
| [RoboBenchMart MoveFromBoardToBoardVanishContEnv (fake stand-in)](playground/robots/emb-ai__robobenchmart/README.md) | simulated | R0 | fake | `openai4s lab add robots/emb-ai__robobenchmart` |
| [RoboCAS-v0 (ManiSkill2/SAPIEN mobile Franka arrangement benchmark)](playground/robots/notfoundthisperson__robocas-v0/README.md) | simulated | R0 | fake | `openai4s lab add robots/notfoundthisperson__robocas-v0` |
| [RoboCasa GR-1 Tabletop task (Gymnasium GrootRoboCasaEnv)](playground/robots/robocasa__robocasa-gr1-tabletop-tasks/README.md) | simulated | R0 | fake | `openai4s lab add robots/robocasa__robocasa-gr1-tabletop-tasks` |
| [RoboCasa PickPlaceCounterToCabinet (kitchen simulation)](playground/robots/robocasa__robocasa/README.md) | simulated | R1 | fake | `openai4s lab add robots/robocasa__robocasa` |
| [RoboCasa-G1 G1 arms-and-waist tabletop environment (simulation)](playground/robots/hogunkee__robocasa_g1/README.md) | simulated | R1 | fake | `openai4s lab add robots/hogunkee__robocasa_g1` |
| [RoboDesk multi-task manipulation benchmark](playground/robots/google-research__robodesk/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/google-research__robodesk` |
| [RoboDojo task environment (dual X5)](playground/robots/robodojo-benchmark__robodojo/README.md) | simulated | R0 | fake | `openai4s lab add robots/robodojo-benchmark__robodojo` |
| [RoboEval LiftPotPosition (MuJoCo bimanual manipulation)](playground/robots/robo-eval__roboeval/README.md) | simulated | R0 | fake | `openai4s lab add robots/robo-eval__roboeval` |
| [RoboHive FrankaReachFixed-v0 (MuJoCo manipulation environment)](playground/robots/vikashplus__robohive/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vikashplus__robohive` |
| [RoboLab BananaInBowlTask (Isaac Lab)](playground/robots/nvlabs__robolab/README.md) | simulated | R0 | fake | `openai4s lab add robots/nvlabs__robolab` |
| [RoboManipBaselines MuJoCo UR5e cable passing](playground/robots/isri-aist__robomanipbaselines/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/isri-aist__robomanipbaselines` |
| [RoboMimic Deploy Unitree G1 29-DoF (MuJoCo scene)](playground/robots/ccrprepo__robomimic_deploy/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ccrprepo__robomimic_deploy` |
| [robopal DianaMed arm world](playground/robots/nonejou072__robopal/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nonejou072__robopal` |
| [RoboPianist: two Shadow Hands at a simulated piano](playground/robots/google-research__robopianist/README.md) | simulated | R0 | fake | `openai4s lab add robots/google-research__robopianist` |
| [Roboschool InvertedPendulum-v1 (OpenAI Roboschool)](playground/robots/openai__roboschool/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__roboschool` |
| [robosuite Task Zoo HammerPlace environment](playground/robots/arise-initiative__robosuite-task-zoo/README.md) | simulated | R1 | fake | `openai4s lab add robots/arise-initiative__robosuite-task-zoo` |
| [robosuite_models Aloha bimanual arm (MuJoCo model)](playground/robots/arise-initiative__robosuite_models/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/arise-initiative__robosuite_models` |
| [RoboSynChallenge ClickBell (EmbodiChain)](playground/robots/edem-ai__robosynchallenge/README.md) | simulated | R0 | fake | `openai4s lab add robots/edem-ai__robosynchallenge` |
| [Robot Control Stack EmptyWorldFR3 (rcs/fr3)](playground/robots/robotcontrolstack__robot-control-stack/README.md) | simulated | R0 | fake | `openai4s lab add robots/robotcontrolstack__robot-control-stack` |
| [Robot SF social navigation simulation (RobotEnv)](playground/robots/ll7__robot_sf_ll7/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ll7__robot_sf_ll7` |
| [robot_lab Unitree G1 AMP dance (Isaac Lab simulation)](playground/robots/fan-ziqi__robot_lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/fan-ziqi__robot_lab` |
| [RobotEra XBot-L humanoid (MuJoCo model)](playground/robots/roboterax__humanoid-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/roboterax__humanoid-gym` |
| [RoboTerrain RoverEnv (Gazebo Fortress point navigation)](playground/robots/jackvice__roboterrain/README.md) | simulated | R2 | fake | `openai4s lab add robots/jackvice__roboterrain` |
| [Robotiq 2F-85 gripper (MuBlE)](playground/robots/michaal94__muble/README.md) | simulated | R0 | fake | `openai4s lab add robots/michaal94__muble` |
| [ROBOTIS AI Worker FFW-BG2 (MuJoCo model)](playground/robots/robotis-git__robotis_mujoco_menagerie/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/robotis-git__robotis_mujoco_menagerie` |
| [ROBOTIS TurtleBot3 fake simulation node](playground/robots/robotis-git__turtlebot3_simulations/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/robotis-git__turtlebot3_simulations` |
| [Roboverse Widow250Grasp-v0 (PyBullet WidowX 250 simulation)](playground/robots/avisingh599__roboverse/README.md) | simulated | R0 | fake | `openai4s lab add robots/avisingh599__roboverse` |
| [robust-gymnasium CartPole-v1 (classic control)](playground/robots/sail-research-lab__robust-gymnasium/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/sail-research-lab__robust-gymnasium` |
| [ROS Gazebo Gym PandaReach-v1 (Franka Panda reach, simulated)](playground/robots/rickstaa__ros-gazebo-gym/README.md) | simulated | R2 | fake | `openai4s lab add robots/rickstaa__ros-gazebo-gym` |
| [ros_autonomous_slam TurtleBot3 exploration stack](playground/robots/fazildgr8__ros_autonomous_slam/README.md) | simulated | R0 | fake | `openai4s lab add robots/fazildgr8__ros_autonomous_slam` |
| [Rotary inverted pendulum (MuJoCo Gymnasium environment)](playground/robots/ferrolho__rotary-inverted-pendulum/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ferrolho__rotary-inverted-pendulum` |
| [RotorPy Quadrotor-v0 (multirotor reinforcement-learning environment)](playground/robots/spencerfolk__rotorpy/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/spencerfolk__rotorpy` |
| [RotorS Gazebo MAV simulator](playground/robots/ethz-asl__rotors_simulator/README.md) | simulated | R0 | fake | `openai4s lab add robots/ethz-asl__rotors_simulator` |
| [rr-learning CausalWorld TriFinger benchmark (PyBullet)](playground/robots/rr-learning__causalworld/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/rr-learning__causalworld` |
| [RWARE tiny warehouse with one agent](playground/robotic-warehouse/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/semitable__robotic-warehouse` |
| [Safe Multi-Agent Robosuite Baxter bimanual arm (MuJoCo model)](playground/robots/chauncygu__safe-multi-agent-robosuite/README.md) | simulated | R0 | fake | `openai4s lab add robots/chauncygu__safe-multi-agent-robosuite` |
| [Safe-Control-Gym CartPole (PyBullet)](playground/robots/learnsyslab__safe-control-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/learnsyslab__safe-control-gym` |
| [Safety Gym car robot (MuJoCo)](playground/robots/openai__safety-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/openai__safety-gym` |
| [Safety-Gymnasium Point Goal1 (Gymnasium view)](playground/robots/pku-alignment__safety-gymnasium/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/pku-alignment__safety-gymnasium` |
| [Semantic Digital Twin panda single-cube scene (MuJoCo)](playground/robots/cram2__semantic_digital_twin/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/cram2__semantic_digital_twin` |
| [SharpaWave in-hand rotation (Isaac Lab)](playground/robots/sharpa-robotics__sharpa-rl-lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/sharpa-robotics__sharpa-rl-lab` |
| [Sim2Real UR5 task-space environment (ROS Gazebo)](playground/robots/ammar-n-abbas__sim2real-ur-gym-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/ammar-n-abbas__sim2real-ur-gym-gazebo` |
| [SimGAN HopperURDFEnv-v3 (PyBullet hopper)](playground/robots/jyf588__simgan/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jyf588__simgan` |
| [SIMPLE Franka tabletop grasp (MuJoCo)](playground/robots/physical-superintelligence-lab__simple/README.md) | simulated | R0 | fake | `openai4s lab add robots/physical-superintelligence-lab__simple` |
| [Simple Humanoid (MuJoCo MJCF model)](playground/robots/simple-robotics__simple/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/simple-robotics__simple` |
| [SimplerEnv ManiSkill2 real2sim (GraspSingleCokeCanInScene-v0)](playground/robots/simpler-env__maniskill2_real2sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/simpler-env__maniskill2_real2sim` |
| [sjtu_drone Gazebo quadrotor simulation](playground/robots/novog93__sjtu_drone/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/novog93__sjtu_drone` |
| [Skill-aware Panda-gym PandaSkillAware-v3 (PyBullet)](playground/robots/uoe-agents__skill-aware-panda-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/uoe-agents__skill-aware-panda-gym` |
| [Slimebot Volleyball 1-vs-1 (Gym simulation)](playground/robots/jbakams__slimebot-volleyball/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jbakams__slimebot-volleyball` |
| [SO-100 MuJoCo Env01-v1 (reach the block)](playground/robots/lachlanhurst__so100-mujoco-rl/README.md) | simulated | R0 | fake | `openai4s lab add robots/lachlanhurst__so100-mujoco-rl` |
| [SO-101 pouring simulation (So101PourEnv)](playground/robots/medevilunknown__water-pouring-robot-simulation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/medevilunknown__water-pouring-robot-simulation` |
| [SO-ARM100 single-arm manipulation environment (Gymnasium SoArm-v0)](playground/robots/masato-ka__gym-soarm/README.md) | simulated | R0 | fake | `openai4s lab add robots/masato-ka__gym-soarm` |
| [Social Navigation Gym environment (social-nav-train-env-v0)](playground/robots/greg-lund__gym-social-navigation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/greg-lund__gym-social-navigation` |
| [Social Navigation Gym SocialGym-v0](playground/robots/tommasovandermeer__social-navigation-pyenvs/README.md) | simulated | R0 | fake | `openai4s lab add robots/tommasovandermeer__social-navigation-pyenvs` |
| [SofaGym soft trunk (trunk-v0)](playground/robots/sofadefrost__sofagym/README.md) | simulated | R0 | fake | `openai4s lab add robots/sofadefrost__sofagym` |
| [SoftGym PourWaterPosControlEnv (key_point, rotation_bottom)](playground/robots/xingyu-lin__softgym/README.md) | simulated | R0 | fake | `openai4s lab add robots/xingyu-lin__softgym` |
| [SoftVTBench Isaac-Libero-Franka-IK-v0 (Libero, Franka IK)](playground/robots/tuojingai__softvtbench/README.md) | simulated | R0 | fake | `openai4s lab add robots/tuojingai__softvtbench` |
| [SoulsGym Iudex Gundyr (Dark Souls III)](playground/robots/amacati__soulsgym/README.md) | simulated | R0 | fake | `openai4s lab add robots/amacati__soulsgym` |
| [Space Robotics Bench _manipulation template (Isaac Sim Gymnasium environment)](playground/robots/andrejorsula__space_robotics_bench/README.md) | simulated | R0 | fake | `openai4s lab add robots/andrejorsula__space_robotics_bench` |
| [SPDR Bot quadruped direct task (Isaac Lab)](playground/robots/indystrycc__spdrbot/README.md) | simulated | R0 | fake | `openai4s lab add robots/indystrycc__spdrbot` |
| [Squint SO-101 LiftCube (ManiSkill)](playground/robots/aalmuzairee__squint/README.md) | simulated | R0 | fake | `openai4s lab add robots/aalmuzairee__squint` |
| [SRU visual navigation (Isaac Lab, AoW-D)](playground/robots/leggedrobotics__sru-navigation-sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/leggedrobotics__sru-navigation-sim` |
| [Stable Retro (Gymnasium console emulation)](playground/robots/farama-foundation__stable-retro/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__stable-retro` |
| [StalkerDroneRL QuadcopterTrackingEnv (ROS 2 + Gazebo simulation)](playground/robots/lionlai1989__stalkerdronerl/README.md) | simulated | R0 | fake | `openai4s lab add robots/lionlai1989__stalkerdronerl` |
| [Stanford Robotics Kitchen Panda (MuJoCo model)](playground/robots/openretriever__stanford-robotics-kitchen/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/openretriever__stanford-robotics-kitchen` |
| [StrideSim ANYmal-D flat velocity tracking (Isaac Lab task)](playground/robots/auturbo__stridesim/README.md) | simulated | R0 | fake | `openai4s lab add robots/auturbo__stridesim` |
| [SUMO-RL traffic signal control (single intersection, simulated)](playground/robots/lucasalegre__sumo-rl/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/lucasalegre__sumo-rl` |
| [Sunblaze CartPole-v0 (deterministic classic control)](playground/robots/sunblaze-ucb__rl-generalization/README.md) | simulated | R0 | fake | `openai4s lab add robots/sunblaze-ucb__rl-generalization` |
| [Surreal Robotics Suite DoorOpen environment](playground/robots/stanfordvl__lasersuite/README.md) | simulated | R0 | fake | `openai4s lab add robots/stanfordvl__lasersuite` |
| [SurRoL ECMReach-v0 (laparoscopic ECM reach)](playground/robots/vcl-hnu__surgvla/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vcl-hnu__surgvla` |
| [SustainCluster TaskSchedulingEnv (geo-distributed datacenter scheduling benchmark)](playground/robots/hewlettpackard__sustain-cluster/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hewlettpackard__sustain-cluster` |
| [SustainDC data-center control benchmark](playground/robots/hewlettpackard__dc-rl/README.md) | simulated | R0 | fake | `openai4s lab add robots/hewlettpackard__dc-rl` |
| [swarm_sync_sim lock-step simulation clock](playground/robots/shupx__swarm_sync_sim/README.md) | simulated | R0 | fake | `openai4s lab add robots/shupx__swarm_sync_sim` |
| [TacEx Ball Rolling (Isaac Lab privileged task)](playground/robots/dh-ng__tacex/README.md) | simulated | R0 | fake | `openai4s lab add robots/dh-ng__tacex` |
| [Tactile Simulation TactilePush-v1 (tactile pushing)](playground/robots/eanswer__tactilesimulation/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/eanswer__tactilesimulation` |
| [tactile_gym edge_follow-v0 (PyBullet simulation)](playground/robots/ac-93__tactile_gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ac-93__tactile_gym` |
| [TAVIS humanoid-torso active-vision benchmark (Isaac Lab-Arena)](playground/robots/spiglerg__tavis/README.md) | simulated | R0 | fake | `openai4s lab add robots/spiglerg__tavis` |
| [TDW-MAT transport_challenge_MA (ThreeDWorld multi-agent transport)](playground/robots/umass-foundation-model__co-llm-agents/README.md) | simulated | R0 | fake | `openai4s lab add robots/umass-foundation-model__co-llm-agents` |
| [Tiny Differentiable Simulator CartPole (CartpolePyTinyDiffSim-v0)](playground/robots/erwincoumans__tiny-differentiable-simulator/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/erwincoumans__tiny-differentiable-simulator` |
| [ToddlerBot 2XC scene (MuJoCo)](playground/robots/hshi74__toddlerbot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hshi74__toddlerbot` |
| [TortoiseBot Ignition simulation environment](playground/robots/rigbetellabs__tortoisebot/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/rigbetellabs__tortoisebot` |
| [TrackerLab Unitree G1 23-DoF motion tracking (Isaac Lab simulation)](playground/robots/renforce-dynamics__trackerlab/README.md) | simulated | R0 | fake | `openai4s lab add robots/renforce-dynamics__trackerlab` |
| [trajopt 7-DoF reacher MuJoCo model](playground/robots/aravindr93__trajopt/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/aravindr93__trajopt` |
| [TRLC DK1 bimanual blocks scene (robo-lab)](playground/robots/joshnegreanu__robo-lab/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/joshnegreanu__robo-lab` |
| [TurtleBot4 Gymnasium environment](playground/robots/anurye__gym-turtlebot/README.md) | simulated | R2 | fake | `openai4s lab add robots/anurye__gym-turtlebot` |
| [UAV DRL obstacle-avoidance DroneGymGazeboEnv-v0](playground/robots/patmce__uav-drl-oa-gymnasium-ros-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/patmce__uav-drl-oa-gymnasium-ros-gazebo` |
| [UAV Navigation DRL AirSim (NH_center, SimpleMultirotor 3D)](playground/robots/heleidsn__uav_navigation_drl_airsim/README.md) | simulated | R0 | fake | `openai4s lab add robots/heleidsn__uav_navigation_drl_airsim` |
| [UFACTORY xArm6 Reach (panda-gym / PyBullet)](playground/robots/xarm-developer__uf-gym/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/xarm-developer__uf-gym` |
| [Unitree A1 quadruped (MuJoCo model)](playground/robots/vikashplus__unitree_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vikashplus__unitree_sim` |
| [Unitree B1 Simulation Environment (B1Sim)](playground/robots/robotcasters__b1env/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/robotcasters__b1env` |
| [Unitree B2 MuJoCo scene](playground/robots/geo-jtao__unitree_robot_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/geo-jtao__unitree_robot_sim` |
| [Unitree G1 29-DOF (MuJoCo simulation)](playground/robots/shanpenghui__robomimicdeploy_g1/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/shanpenghui__robomimicdeploy_g1` |
| [Unitree G1 29-DoF (PolySim MuJoCo scene)](playground/robots/embomaster__polysim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/embomaster__polysim` |
| [Unitree G1 29-DOF Dex1 whole-body cylinder task (Isaac Lab)](playground/robots/unitreerobotics__unitree_sim_isaaclab/README.md) | simulated | R0 | fake | `openai4s lab add robots/unitreerobotics__unitree_sim_isaaclab` |
| [Unitree G1 29-DOF loco-manipulation model (MuJoCo)](playground/robots/nvlabs__humanoidmimicgen/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nvlabs__humanoidmimicgen` |
| [Unitree G1 29-DoF MuJoCo plant (DDC benchmark)](playground/robots/zhouyikaiii__ddc/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/zhouyikaiii__ddc` |
| [Unitree G1 AMP locomotion in Isaac Lab (legged_lab)](playground/robots/zitongbai__legged_lab/README.md) | simulated | R0 | fake | `openai4s lab add robots/zitongbai__legged_lab` |
| [Unitree G1 humanoid (MuJoCo scene g1_53dof)](playground/robots/yueruyin__robot-unitree-g1/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/yueruyin__robot-unitree-g1` |
| [Unitree G1 humanoid (MuJoCo simulation)](playground/robots/lhy6900__mujoco-viewer-plus/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/lhy6900__mujoco-viewer-plus` |
| [Unitree Go1 quadruped (MuJoCo torque scene)](playground/robots/nimazareian__quadruped-rl-locomotion/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nimazareian__quadruped-rl-locomotion` |
| [Unitree Go2 convex MPC scene (MuJoCo)](playground/robots/elijah-waichong-chan__go2-convex-mpc/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/elijah-waichong-chan__go2-convex-mpc` |
| [Unitree Go2 flat-terrain MJCF scene (RSR-MJX)](playground/robots/sunnyshi0310__rsr-mjx/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/sunnyshi0310__rsr-mjx` |
| [Unitree Go2 in Isaac Sim / Isaac Lab (rough terrain)](playground/robots/zhefan-xu__isaac-go2-ros2/README.md) | simulated | R0 | fake | `openai4s lab add robots/zhefan-xu__isaac-go2-ros2` |
| [Unitree Go2 Isaac Lab flat-ground task](playground/robots/sallu-786__go2_isaac_ros2/README.md) | simulated | R0 | fake | `openai4s lab add robots/sallu-786__go2_isaac_ros2` |
| [Unitree Go2 MuJoCo parkour scene](playground/robots/darshmenon__quadruped-robotics-stack/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/darshmenon__quadruped-robotics-stack` |
| [Unitree GO2 parkour deployment (MuJoCo simulation)](playground/robots/cai23sbp__go2_parkour_deploy/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/cai23sbp__go2_parkour_deploy` |
| [Unitree Go2 ROS 2 pybullet simulation](playground/robots/inria-paris-robotics-lab__unitree_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/inria-paris-robotics-lab__unitree_simulation` |
| [Unitree Go2 velocity task in Isaac Sim / Isaac Lab (go2_omniverse)](playground/robots/abizovnuralem__go2_omniverse/README.md) | simulated | R0 | fake | `openai4s lab add robots/abizovnuralem__go2_omniverse` |
| [Unitree H2 (MuJoCo)](playground/robots/unitreerobotics__unitree_mujoco/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/unitreerobotics__unitree_mujoco` |
| [Unitree RL Gym Go2 training world](playground/robots/unitreerobotics__unitree_rl_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/unitreerobotics__unitree_rl_gym` |
| [UnrealZoo UnrealMujoco Go1 (UnrealCV MuJoCo simulation)](playground/robots/unrealzoo__unrealzoo-gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/unrealzoo__unrealzoo-gym` |
| [UR5 arm with Robotiq-85/140 gripper in a PyBullet push-and-grasp scene](playground/robots/electronicelephant__pybullet_ur5_robotiq/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/electronicelephant__pybullet_ur5_robotiq` |
| [UR5 grasp and Kinect Gazebo simulation](playground/robots/zzy5510__ur5-grasp-and-kinect-demo-on-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/zzy5510__ur5-grasp-and-kinect-demo-on-gazebo` |
| [UR5 unscrewing Gym environment over ROS/Gazebo](playground/robots/geonhee-lee__ur5_ros_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/geonhee-lee__ur5_ros_gym` |
| [UR5 with Robotiq 85 gripper (MuJoCo scene)](playground/robots/cxy1997__robotiq-ur5/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/cxy1997__robotiq-ur5` |
| [UR5/RG2 Reach (Ignition Gazebo simulation)](playground/robots/edvardsz__ur5_gym/README.md) | simulated | R0 | fake | `openai4s lab add robots/edvardsz__ur5_gym` |
| [UR5e reach Gymnasium environment](playground/robots/darshmenon__ur3_ros2_pick_and_place/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/darshmenon__ur3_ros2_pick_and_place` |
| [URSim underwater-vehicle simulator](playground/robots/srmauvsoftware__ursim/README.md) | simulated | R0 | fake | `openai4s lab add robots/srmauvsoftware__ursim` |
| [USV_SIM_LSA differential USV simulator](playground/robots/disaster-robotics-proalertas__usv_sim_lsa/README.md) | simulated | R2 | fake | `openai4s lab add robots/disaster-robotics-proalertas__usv_sim_lsa` |
| [UUV Simulator underwater current environment](playground/robots/uuvsimulator__uuv_simulator/README.md) | simulated | R1 | fake | `openai4s lab add robots/uuvsimulator__uuv_simulator` |
| [Variational Automation Benchmark single-arm environment](playground/robots/ehehee__variational-automation-benchmark/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/ehehee__variational-automation-benchmark` |
| [Video to Data G1 29dof MuJoCo scene](playground/robots/nvidia-isaac__video_to_data/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/nvidia-isaac__video_to_data` |
| [VIMA-Bench visual_manipulation, text-prompt variant (PyBullet)](playground/robots/vimalabs__vimabench/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/vimalabs__vimabench` |
| [Virtual RobotX (VRX) simulation environment](playground/robots/osrf__vrx/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/osrf__vrx` |
| [VisFly NavigationEnv (Habitat-Sim quadrotor navigation)](playground/robots/sjtu-visys-team__visfly/README.md) | simulated | R0 | fake | `openai4s lab add robots/sjtu-visys-team__visfly` |
| [ViZDoom Basic (Gymnasium)](playground/robots/farama-foundation__vizdoom/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/farama-foundation__vizdoom` |
| [VLABench xArm7 (MuJoCo scene)](playground/robots/openmoss__vlabench/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/openmoss__vlabench` |
| [VLMbench DropPenColor (Gymnasium state mode)](playground/robots/eric-ai-lab__vlmbench/README.md) | simulated | R0 | fake | `openai4s lab add robots/eric-ai-lab__vlmbench` |
| [VMAS balance scenario behind the Gymnasium wrapper](playground/robots/proroklab__vectorizedmultiagentsimulator/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/proroklab__vectorizedmultiagentsimulator` |
| [Warehouse robot simulation (ROS 1 / Gazebo)](playground/robots/rodriguesrenato__warehouse_robot_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/rodriguesrenato__warehouse_robot_simulation` |
| [Warehouse Simulation Toolkit (Gazebo, Pioneer 3DX)](playground/robots/wh200720041__warehouse_simulation_toolkit/README.md) | simulated | R2 | fake | `openai4s lab add robots/wh200720041__warehouse_simulation_toolkit` |
| [WarpAUV IsaacLab direct environment](playground/robots/warplab__isaac-auv-env/README.md) | simulated | R0 | fake | `openai4s lab add robots/warplab__isaac-auv-env` |
| [Webots drone fire-scenario environment (vector observation)](playground/robots/angel-ayala__gym-webots-drone/README.md) | simulated | R0 | fake | `openai4s lab add robots/angel-ayala__gym-webots-drone` |
| [Webots gym_env Panda bridge](playground/robots/alexanderkeijzer__ros-gym-env-webots/README.md) | simulated | R2 | fake | `openai4s lab add robots/alexanderkeijzer__ros-gym-env-webots` |
| [Webots Pioneer3at pole balancer (legacy gym)](playground/robots/lukicdarkoo__webots-gym-example/README.md) | simulated | R0 | fake | `openai4s lab add robots/lukicdarkoo__webots-gym-example` |
| [Wheel-legged Genesis environment (CJ-003)](playground/robots/albusgive__wheel_legged_genesis/README.md) | simulated | R0 | fake | `openai4s lab add robots/albusgive__wheel_legged_genesis` |
| [WheeledLab MuSHR drift (Isaac Lab task)](playground/robots/uwrobotlearning__wheeledlab/README.md) | simulated | R0 | fake | `openai4s lab add robots/uwrobotlearning__wheeledlab` |
| [Whip targeting 3D scene (MuJoCo, target 1)](playground/robots/mosesandlily__whip-project-targeting/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/mosesandlily__whip-project-targeting` |
| [WorldComposer Tableware (Isaac Lab DirectRLEnv)](playground/robots/jaber628__worldcomposer/README.md) | simulated | R0 | fake | `openai4s lab add robots/jaber628__worldcomposer` |
| [WPR Gazebo mobile-robot simulation](playground/robots/6-robot__wpr_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/6-robot__wpr_simulation` |
| [Wuji Hand left with soft pad (MuJoCo)](playground/robots/wuji-technology__wuji-description/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/wuji-technology__wuji-description` |
| [Yertle quadruped locomotion environment (PyBullet)](playground/robots/jerome-graves__yertle/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/jerome-graves__yertle` |

## Electronics and measurement

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [A2D electronic load](playground/labs/mba2d__test_equipment_control/README.md) | hardware | R1 | fake | `openai4s lab add labs/mba2d__test_equipment_control` |
| [AD9959 four-channel DDS (DDS_ESP32_lab.DDS_ESP32)](playground/labs/iherrbenza__ad9959_python/README.md) | hardware | R1 | fake | `openai4s lab add labs/iherrbenza__ad9959_python` |
| [Agilent 33220A arbitrary waveform generator](playground/labs/alexshkarin__pylablib-v0/README.md) | hardware | R1 | fake | `openai4s lab add labs/alexshkarin__pylablib-v0` |
| [Agilent 33600A arbitrary waveform generator](playground/labs/samdejong86__agilent33600/README.md) | hardware | R1 | fake | `openai4s lab add labs/samdejong86__agilent33600` |
| [Agilent E8257D PSG signal generator](playground/labs/smithsonian__rxlab-instruments/README.md) | hardware | R1 | fake | `openai4s lab add labs/smithsonian__rxlab-instruments` |
| [Agilent PSA spectrum analyser (labtoolkit AgilentE44nn)](playground/labs/davidlutton__labtoolkit/README.md) | hardware | R1 | fake | `openai4s lab add labs/davidlutton__labtoolkit` |
| [ALBA EM2 four-channel electrometer](playground/labs/maxiv-kitscontrols__sardana-albaem/README.md) | hardware | R1 | fake | `openai4s lab add labs/maxiv-kitscontrols__sardana-albaem` |
| [Anritsu MS2830A spectrum analyzer (autolab Driver_VISA)](playground/labs/autolab-project__autolab-drivers/README.md) | hardware | R1 | fake | `openai4s lab add labs/autolab-project__autolab-drivers` |
| [BMG microplate reader incubator and status (sidecar.bmg_interface.BmgCom)](playground/labs/ad-sdl__bmg_module/README.md) | hardware | R2 | fake | `openai4s lab add labs/ad-sdl__bmg_module` |
| [CompactERAS four-channel electrometer (read only)](playground/labs/cnpem__sophys-common/README.md) | hardware | R0 | fake | `openai4s lab add labs/cnpem__sophys-common` |
| [DECTRIS Eiger area detector (dodal)](playground/labs/diamondlightsource__dodal/README.md) | hardware | R1 | fake | `openai4s lab add labs/diamondlightsource__dodal` |
| [Digimess PN300 power supply](playground/labs/akperuht__pydaq/README.md) | hardware | R2 | fake | `openai4s lab add labs/akperuht__pydaq` |
| [DvG Arduino lock-in amplifier (Alia_protocol_serial.Alia)](playground/labs/dennis-van-gils__dvg_arduino_lock-in_amp/README.md) | hardware | R1 | fake | `openai4s lab add labs/dennis-van-gils__dvg_arduino_lock-in_amp` |
| [EA-PS 10060-170 programmable DC source (PV emulator)](playground/labs/laristizabal1__pv-emulator/README.md) | hardware | R2 | fake | `openai4s lab add labs/laristizabal1__pv-emulator` |
| [ECE Tool Suite oscilloscope (ece_suite.instruments.keysight.KeysightScope)](playground/labs/karimrayttu__ece-tool-suite/README.md) | hardware | R1 | fake | `openai4s lab add labs/karimrayttu__ece-tool-suite` |
| [Elveflow OB1 pressure controller (pycrofluidics.OB1elve)](playground/labs/wetenschaap__pycrofluidics/README.md) | hardware | R2 | fake | `openai4s lab add labs/wetenschaap__pycrofluidics` |
| [Granville-Phillips 350 ion gauge controller](playground/labs/alphatra__vacuum-instrument-monitor/README.md) | hardware | R2 | fake | `openai4s lab add labs/alphatra__vacuum-instrument-monitor` |
| [GW Instek AFG-2225 arbitrary function generator](playground/labs/ilovebacteria__test-instrument-automation-open-version/README.md) | hardware | R1 | fake | `openai4s lab add labs/ilovebacteria__test-instrument-automation-open-version` |
| [GW Instek GPP-4323 DC power supply](playground/labs/alexlegoshin__idm-dnkmetr/README.md) | hardware | R1 | fake | `openai4s lab add labs/alexlegoshin__idm-dnkmetr` |
| [HAMEG HM1507 oscilloscope (serial remote control)](playground/labs/aakafosfor__hameg_hm1507/README.md) | hardware | R1 | fake | `openai4s lab add labs/aakafosfor__hameg_hm1507` |
| [Hanmatek HM bench supply (labmastro Modbus RTU)](playground/labs/josuablejeru__labmastro/README.md) | hardware | R2 | fake | `openai4s lab add labs/josuablejeru__labmastro` |
| [Hantek 1008C eight-channel USB instrument (pyhantek1008C.Hantek1008)](playground/labs/vadter__hantek1008c/README.md) | hardware | R1 | fake | `openai4s lab add labs/vadter__hantek1008c` |
| [Hantek 1008C USB oscilloscope (hantek1008.Hantek1008)](playground/labs/mfg92__hantek1008py/README.md) | hardware | R1 | fake | `openai4s lab add labs/mfg92__hantek1008py` |
| [Hantek 6022BE USB oscilloscope (pyhantek6022BE.Hantek)](playground/labs/vadter__hantek6022be/README.md) | hardware | R1 | fake | `openai4s lab add labs/vadter__hantek6022be` |
| [HP 6632B DC source (py6632B.HP6632B)](playground/labs/tipith__py6632b/README.md) | hardware | R2 | fake | `openai4s lab add labs/tipith__py6632b` |
| [HP 89400 series vector signal analyzer (HP894xx.HP89400Device)](playground/labs/snhobbs__hp894xx/README.md) | hardware | R0 | fake | `openai4s lab add labs/snhobbs__hp894xx` |
| [INSTRUSTAR ISDS205B USB oscilloscope (instrustar.Scope)](playground/labs/gridinwork__ai-oscilloscope-isds205b/README.md) | hardware | R1 | fake | `openai4s lab add labs/gridinwork__ai-oscilloscope-isds205b` |
| [ISEG SHQ/NQH series high-voltage supply](playground/labs/silab-bonn__basil/README.md) | hardware | R3 | fake | `openai4s lab add labs/silab-bonn__basil` |
| [Jackson Labs Low Noise Rubidium GNSDO](playground/labs/pangea567__gnsdo-scpi-simulator/README.md) | hardware | R0 | fake | `openai4s lab add labs/pangea567__gnsdo-scpi-simulator` |
| [Joy-IT JDS6600-15 DDS signal generator](playground/labs/lpender3672__mcp-hardware-tools/README.md) | hardware | R1 | fake | `openai4s lab add labs/lpender3672__mcp-hardware-tools` |
| [Keithley 2000 multimeter](playground/labs/t--wagner__pymeasure/README.md) | hardware | R1 | fake | `openai4s lab add labs/t--wagner__pymeasure` |
| [Keithley 2100 digital multimeter](playground/labs/pymodaq__pymodaq_plugins_keithley/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_keithley` |
| [Keithley 2200 series programmable DC power supply (KEI2220S)](playground/labs/aaron-mott__keithley-2200/README.md) | hardware | R3 | fake | `openai4s lab add labs/aaron-mott__keithley-2200` |
| [Keithley 2230G multi-channel power supply](playground/labs/aaron-mott__keithley-2230g/README.md) | hardware | R3 | fake | `openai4s lab add labs/aaron-mott__keithley-2230g` |
| [Keithley 2400 series source measure unit](playground/labs/natlabrockies__keithley_gpt/README.md) | hardware | R1 | fake | `openai4s lab add labs/natlabrockies__keithley_gpt` |
| [Keithley 2400 source-measure unit](playground/labs/baroobob__keithley2400/README.md) | hardware | R3 | fake | `openai4s lab add labs/baroobob__keithley2400` |
| [Keithley 2450 source-measure unit](playground/labs/yongxb__keithley-smu-controls/README.md) | hardware | R3 | fake | `openai4s lab add labs/yongxb__keithley-smu-controls` |
| [Keithley DAQ6510 data acquisition system (identity only)](playground/labs/croesnick__keithley-daq6510/README.md) | hardware | R0 | fake | `openai4s lab add labs/croesnick__keithley-daq6510` |
| [Keithley DMM6500 multimeter](playground/labs/pymeasure__pymeasure/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymeasure__pymeasure` |
| [Keysight 33210A function generator](playground/labs/jrafolsr__pyinstruments/README.md) | hardware | R1 | fake | `openai4s lab add labs/jrafolsr__pyinstruments` |
| [Keysight E4980A precision LCR meter](playground/labs/capotosto__py_instrument_driver_package/README.md) | hardware | R1 | fake | `openai4s lab add labs/capotosto__py_instrument_driver_package` |
| [Keysight InfiniiVision 1200 X-Series oscilloscope (keysight_dsox1200.DSOX1200)](playground/labs/jovanmarkov96__keysight-dsox1200-control/README.md) | hardware | R1 | fake | `openai4s lab add labs/jovanmarkov96__keysight-dsox1200-control` |
| [Keysight InfiniiVision oscilloscope](playground/labs/asvela__keyoscacquire/README.md) | hardware | R1 | fake | `openai4s lab add labs/asvela__keyoscacquire` |
| [Keysight InfiniiVision oscilloscope (keyscope-mcp.Oscilloscope)](playground/labs/antercreeper__keyscope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/antercreeper__keyscope-mcp` |
| [Keysight InfiniiVision oscilloscope over SCPI (osc.scope.Scope)](playground/labs/valiantandupright__oscilloscope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/valiantandupright__oscilloscope-mcp` |
| [Keysight N5182B signal generator](playground/labs/feifanphys__instrumentdriver/README.md) | hardware | R1 | fake | `openai4s lab add labs/feifanphys__instrumentdriver` |
| [Keysight/Agilent MSOX2024A oscilloscope (scope-mcp.Scope)](playground/labs/netlist-studio__scope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/netlist-studio__scope-mcp` |
| [Korad KC3405P power supply (korad.KC3405P)](playground/labs/steinkohl__korad_powersupply/README.md) | hardware | R2 | fake | `openai4s lab add labs/steinkohl__korad_powersupply` |
| [LabJack U12 USB DAQ (Lantz U12)](playground/labs/labpy__lantz/README.md) | hardware | R1 | fake | `openai4s lab add labs/labpy__lantz` |
| [LabJack U3 USB DAQ (LabJackPython U3)](playground/labs/labjack__labjackpython/README.md) | hardware | R1 | fake | `openai4s lab add labs/labjack__labjackpython` |
| [LCLS TPR trigger channel (pcdsdevices.TprTrigger)](playground/labs/pcdshub__pcdsdevices/README.md) | hardware | R1 | fake | `openai4s lab add labs/pcdshub__pcdsdevices` |
| [LeCroy MAUI oscilloscope (LeCroyScope)](playground/labs/lucasgerads__lecroy-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/lucasgerads__lecroy-mcp` |
| [LeCroy oscilloscope (lecroy.lecroy)](playground/labs/charkster__lecroy/README.md) | hardware | R1 | fake | `openai4s lab add labs/charkster__lecroy` |
| [LeCroy WaveRunner 104MXi-A oscilloscope](playground/labs/python-ivi__python-ivi/README.md) | hardware | R1 | fake | `openai4s lab add labs/python-ivi__python-ivi` |
| [Mini-Circuits RCDAT USB switch attenuator](playground/labs/usnistgov__ssmdevices/README.md) | hardware | R1 | fake | `openai4s lab add labs/usnistgov__ssmdevices` |
| [NI PXIe oscilloscope (niscope DirectBackend)](playground/labs/ymzds__niscope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/ymzds__niscope-mcp` |
| [NI-DAQmx analog input task (voltage measurement)](playground/labs/ni__nidaqmx-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/ni__nidaqmx-python` |
| [NI-DAQmx analog output (PyMoDAQ DAQ_NIDAQmx_Actuator)](playground/labs/pymodaq__pymodaq_plugins_daqmx/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_daqmx` |
| [OIC Arduino DAQ / meter](playground/labs/lachlangunn__oic/README.md) | hardware | R1 | fake | `openai4s lab add labs/lachlangunn__oic` |
| [Olin ModCon USB source-measure unit](playground/labs/itdaniher__olin-smus/README.md) | hardware | R2 | fake | `openai4s lab add labs/itdaniher__olin-smus` |
| [Oscilloscope MCP Ethernet backend (oscilloscope_mcp.EthernetOscilloscope)](playground/labs/manasp21__oscilloscope_mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/manasp21__oscilloscope_mcp` |
| [OWON power supply (owon_ps.OwonPowerSupply)](playground/labs/sergey12malyshev__owon-power-supply-driver/README.md) | hardware | R1 | fake | `openai4s lab add labs/sergey12malyshev__owon-power-supply-driver` |
| [Owon/Abestop DS1102 oscilloscope (ds1102_mcp.ScopeController)](playground/labs/kletternaut__scopemcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/kletternaut__scopemcp` |
| [PicoScope 5000A/B series oscilloscope (pico_mcp.scope.Scope)](playground/labs/schimmilab__pico-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/schimmilab__pico-mcp` |
| [Programmable DC power supply (PowerSupply_Automation.py, DCsupply_1)](playground/labs/madhankumar623__instruments_automation_scpi_commands/README.md) | hardware | R2 | fake | `openai4s lab add labs/madhankumar623__instruments_automation_scpi_commands` |
| [pyinstrument PSupply power supply](playground/labs/sanket7941__pyinstrument/README.md) | hardware | R1 | fake | `openai4s lab add labs/sanket7941__pyinstrument` |
| [Red Pitaya SCPI client (redpitaya_client.RedPitayaClient)](playground/labs/andmorifa__instrument-control-python/README.md) | hardware | R0 | fake | `openai4s lab add labs/andmorifa__instrument-control-python` |
| [RIGOL DG4202 signal source (WaveBench dg4202 driver)](playground/labs/scaxlibur__wavebench/README.md) | hardware | R1 | fake | `openai4s lab add labs/scaxlibur__wavebench` |
| [Rigol DHO oscilloscope through rigol-dho-mcp (controlled MCP contract)](playground/labs/mattjax16__rigol-dho-mcp/README.md) | hardware | R0 | fake | `openai4s lab add labs/mattjax16__rigol-dho-mcp` |
| [RIGOL DHO800/DHO900 oscilloscope](playground/labs/davehe929__scopebench-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/davehe929__scopebench-mcp` |
| [RIGOL DHO824 oscilloscope](playground/labs/aimoda__rigol-dho824-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/aimoda__rigol-dho824-mcp` |
| [RIGOL DP832A DC power supply](playground/labs/majidbenk__interfaz-virtual-control-remoto-instrumentos-rigol/README.md) | hardware | R1 | fake | `openai4s lab add labs/majidbenk__interfaz-virtual-control-remoto-instrumentos-rigol` |
| [RIGOL DP832A triple-channel DC power supply](playground/labs/jasapp__rigol/README.md) | hardware | R1 | fake | `openai4s lab add labs/jasapp__rigol` |
| [Rigol DS1000Z series oscilloscope (oscilloscope_functions.oscilloscope)](playground/labs/pmezydlo__oscilloscope_lan_data_capture/README.md) | hardware | R0 | fake | `openai4s lab add labs/pmezydlo__oscilloscope_lan_data_capture` |
| [RIGOL DS1000Z-series oscilloscope (RigolDs1000z)](playground/labs/masahiro-999__oscilloscope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/masahiro-999__oscilloscope-mcp` |
| [RIGOL DS1054Z oscilloscope](playground/labs/abduznik__instrumation/README.md) | hardware | R1 | fake | `openai4s lab add labs/abduznik__instrumation` |
| [RIGOL MHO98 oscilloscope](playground/labs/kitour__rigol-mho98-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/kitour__rigol-mho98-mcp` |
| [RIGOL MSO5000 series oscilloscope (pymso5000.Scope)](playground/labs/mabl__pymso5000/README.md) | hardware | R1 | fake | `openai4s lab add labs/mabl__pymso5000` |
| [RIGOL oscilloscope (rigol_oscilloscope_mcp.ScopeDriver)](playground/labs/zinntikumugai__rigol-oscilloscope-mcp/README.md) | hardware | R1 | fake | `openai4s lab add labs/zinntikumugai__rigol-oscilloscope-mcp` |
| [Rohde & Schwarz FSV3030 spectrum analyzer](playground/labs/zhangxp93__pyinsts/README.md) | hardware | R1 | fake | `openai4s lab add labs/zhangxp93__pyinsts` |
| [Rohde & Schwarz FSWP phase noise analyzer (rssd PNA class)](playground/labs/mclim9__rssd/README.md) | hardware | R1 | fake | `openai4s lab add labs/mclim9__rssd` |
| [Rohde & Schwarz NGMO2 channel A](playground/labs/eta-systems__labor-gpib/README.md) | hardware | R2 | fake | `openai4s lab add labs/eta-systems__labor-gpib` |
| [RP2DAQ board (rp2daq.Rp2daq)](playground/labs/filipdominec__rp2daq/README.md) | hardware | R2 | fake | `openai4s lab add labs/filipdominec__rp2daq` |
| [Sartorius balance via sartoriuslib](playground/labs/graysonbellamy__sartoriuslib/README.md) | hardware | R1 | fake | `openai4s lab add labs/graysonbellamy__sartoriuslib` |
| [Siglent SDG 2042X function/arbitrary waveform generator](playground/labs/quantumllama__python-lab-drivers/README.md) | hardware | R1 | fake | `openai4s lab add labs/quantumllama__python-lab-drivers` |
| [Siglent SDS2000X Plus through lxkang00/oscilloscope-mcp (SCPI transport)](playground/labs/lxkang00__oscilloscope-mcp/README.md) | hardware | R0 | fake | `openai4s lab add labs/lxkang00__oscilloscope-mcp` |
| [Siglent SPD3303 series power supply (instro.psu.drivers.siglent_spd3303.SiglentSPD3303)](playground/labs/nominal-io__instro/README.md) | hardware | R1 | fake | `openai4s lab add labs/nominal-io__instro` |
| [Siglent SPD3303X programmable power supply](playground/labs/little-did-i-know__scpi-instrument-control/README.md) | hardware | R1 | fake | `openai4s lab add labs/little-did-i-know__scpi-instrument-control` |
| [SQUAD Lab AD75019 crosspoint switch (qcdrivers Muxi)](playground/labs/squad-lab__qcdrivers/README.md) | hardware | R1 | fake | `openai4s lab add labs/squad-lab__qcdrivers` |
| [SRS DG645 digital delay generator](playground/labs/raphaelsura__pythonphotonicslab/README.md) | hardware | R1 | fake | `openai4s lab add labs/raphaelsura__pythonphotonicslab` |
| [SRS SR830 lock-in amplifier](playground/labs/ari1127__sr830/README.md) | hardware | R1 | fake | `openai4s lab add labs/ari1127__sr830` |
| [SRS SR830 lock-in amplifier](playground/labs/jonathanvanschenck__sr830-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/jonathanvanschenck__sr830-python` |
| [SRS SR830 lock-in amplifier](playground/labs/ludwigregalado__lock-in_sr830/README.md) | hardware | R1 | fake | `openai4s lab add labs/ludwigregalado__lock-in_sr830` |
| [SRS SR860 lock-in amplifier](playground/labs/thinksrs__srsinst.sr860/README.md) | hardware | R1 | fake | `openai4s lab add labs/thinksrs__srsinst.sr860` |
| [SRS SR865 lock-in amplifier](playground/labs/naqslab__naqslab_devices/README.md) | hardware | R1 | fake | `openai4s lab add labs/naqslab__naqslab_devices` |
| [Stanford Research Systems SR860 DSP lock-in amplifier](playground/labs/sqlim__sr860-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/sqlim__sr860-python` |
| [Tecan SparkControl microplate reader (spark_control_automation.SparkControlClient)](playground/labs/aaronslaff__tecan_sparkcontrol/README.md) | hardware | R2 | fake | `openai4s lab add labs/aaronslaff__tecan_sparkcontrol` |
| [Tektronix 4/5/6 Series MSO waveform download (curvequery)](playground/labs/tektronix__curvequery/README.md) | hardware | R0 | fake | `openai4s lab add labs/tektronix__curvequery` |
| [Tektronix AFG1000/AFG3000 arbitrary function generator](playground/labs/asvela__tektronix-func-gen/README.md) | hardware | R1 | fake | `openai4s lab add labs/asvela__tektronix-func-gen` |
| [Tektronix BERTScope bit error rate analyzer (sindri.tektronix.bertscope:BERTScope_TCP)](playground/labs/sfinucane__sindri/README.md) | hardware | R1 | fake | `openai4s lab add labs/sfinucane__sindri` |
| [Tektronix DPO70000 oscilloscope](playground/labs/gregmoille__instrumentcontrol/README.md) | hardware | R1 | fake | `openai4s lab add labs/gregmoille__instrumentcontrol` |
| [Tektronix DPO70000 oscilloscope (instrumentkit)](playground/labs/instrumentkit__instrumentkit/README.md) | hardware | R0 | fake | `openai4s lab add labs/instrumentkit__instrumentkit` |
| [Tektronix MDO3000 series oscilloscope (tekinstr.Oscilloscope)](playground/labs/l-johnston__tekinstr/README.md) | hardware | R1 | fake | `openai4s lab add labs/l-johnston__tekinstr` |
| [Tektronix TBS2000B oscilloscope](playground/labs/xzf89718__oscilloscope_scripts/README.md) | hardware | R1 | fake | `openai4s lab add labs/xzf89718__oscilloscope_scripts` |
| [Tektronix TDS 3052 oscilloscope](playground/labs/samdejong86__tektronix-serial-daq-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/samdejong86__tektronix-serial-daq-python` |
| [Tektronix TDS3054C oscilloscope (oscilloscope_dimserver)](playground/labs/trash-hold__oscilloscope_dimserver/README.md) | hardware | R1 | fake | `openai4s lab add labs/trash-hold__oscilloscope_dimserver` |
| [uSMU source-measure unit (usmu_py.USMU)](playground/labs/undalogic__usmu_py/README.md) | hardware | R1 | fake | `openai4s lab add labs/undalogic__usmu_py` |
| [Vacuubrand DCP 3000 vacuum controller](playground/labs/tiagocoutinho__vacuubrand/README.md) | hardware | R1 | fake | `openai4s lab add labs/tiagocoutinho__vacuubrand` |
| [Zurich Instruments PQSC trigger distributor (zhinst-qcodes)](playground/labs/zhinst__zhinst-qcodes/README.md) | hardware | R1 | fake | `openai4s lab add labs/zhinst__zhinst-qcodes` |

## Sensors and cameras

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [Andor SDK3 camera (pymodaq_plugins_andor AndorCamera)](playground/labs/pymodaq__pymodaq_plugins_andor/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_andor` |
| [Andor Solis camera (synqs_devices)](playground/labs/fretchen__synqs_devices/README.md) | hardware | R1 | fake | `openai4s lab add labs/fretchen__synqs_devices` |
| [APS storage-ring machine parameters (apstools, read only)](playground/labs/bcda-aps__apstools/README.md) | hardware | R0 | fake | `openai4s lab add labs/bcda-aps__apstools` |
| [Basler camera (ophyd-basler)](playground/labs/bnl-atf__ophyd-basler/README.md) | hardware | R1 | fake | `openai4s lab add labs/bnl-atf__ophyd-basler` |
| [Basler camera (pymodaq_plugins_basler.hardware.basler:BaslerCamera)](playground/labs/pymodaq__pymodaq_plugins_basler/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_basler` |
| [Baumer VCXU-23C GenICam camera](playground/labs/bionanomics__microscope-agent/README.md) | hardware | R1 | fake | `openai4s lab add labs/bionanomics__microscope-agent` |
| [Benning MM12 digital multimeter](playground/labs/urmel79__jupyter_pyvisa_lab/README.md) | hardware | R0 | fake | `openai4s lab add labs/urmel79__jupyter_pyvisa_lab` |
| [BESSY II vacuum sensor (bact2, read only)](playground/labs/tmsangohan__bact2/README.md) | hardware | R1 | fake | `openai4s lab add labs/tmsangohan__bact2` |
| [Communication Instrument serial measurement client](playground/labs/amandavical__comunication-instrument/README.md) | hardware | R1 | fake | `openai4s lab add labs/amandavical__comunication-instrument` |
| [DroneSimLab UE4 camera bridge](playground/robots/orig74__dronesimlab/README.md) | simulated | R0 | fake | `openai4s lab add robots/orig74__dronesimlab` |
| [Duro Inertial GPS ROS 1 driver](playground/robots/szenergy__duro_gps_driver/README.md) | hardware | R0 | fake | `openai4s lab add robots/szenergy__duro_gps_driver` |
| [Easys simulated camera and balloon detector](playground/robots/hrjp__easys_sim/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/hrjp__easys_sim` |
| [Gazebo object state (gazebo_grasp)](playground/robots/jerry-liubb__gazebo_grasp/README.md) | simulated | R0 | fake | `openai4s lab add robots/jerry-liubb__gazebo_grasp` |
| [Hakoniwa infra-sensor position publisher](playground/robots/toppers__hakoniwa-digital-twin/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/toppers__hakoniwa-digital-twin` |
| [IDS uEye camera (pydcu ueye.camera)](playground/labs/bernardokyotoku__pydcu/README.md) | hardware | R1 | fake | `openai4s lab add labs/bernardokyotoku__pydcu` |
| [iGibson TurtleBot RGB camera](playground/robots/goanywherenus__sim_igibson_ros/README.md) | simulated | R0 | fake | `openai4s lab add robots/goanywherenus__sim_igibson_ros` |
| [Intel RealSense D400 series camera](playground/robots/intel__ros2_intel_realsense/README.md) | hardware | R0 | fake | `openai4s lab add robots/intel__ros2_intel_realsense` |
| [Kinect v2 depth camera (iai_kinect2)](playground/robots/code-iai__iai_kinect2/README.md) | hardware | R0 | fake | `openai4s lab add robots/code-iai__iai_kinect2` |
| [LevyLab Multichannel Lock-in (MCLockin)](playground/labs/levylabpitt__levylab-qcodes/README.md) | hardware | R0 | fake | `openai4s lab add labs/levylabpitt__levylab-qcodes` |
| [LI-COR Odyssey Classic 9120 infrared imager (CGI over HTTP)](playground/labs/vcjdeboer__odyssey-app-hap/README.md) | hardware | R2 | fake | `openai4s lab add labs/vcjdeboer__odyssey-app-hap` |
| [Mobipick tables-demo experiment camera](playground/robots/dfki-ni__mobipick_labs/README.md) | simulated | R1 | fake | `openai4s lab add robots/dfki-ni__mobipick_labs` |
| [Multi-Tube-OD-Reader (my_app.classes.device.Device)](playground/labs/natlabrockies__multi-tube-od-reader/README.md) | hardware | R1 | fake | `openai4s lab add labs/natlabrockies__multi-tube-od-reader` |
| [Nuvu EMCCD camera (rax-labscript NuvuCamUtils)](playground/labs/shafinulh__rax-labscript/README.md) | hardware | R2 | fake | `openai4s lab add labs/shafinulh__rax-labscript` |
| [OpenCyberGlove data glove (OpenCyberGlove SDK)](playground/robots/cyberorigin2077__open_cyber_glove/README.md) | hardware | R1 | fake | `openai4s lab add robots/cyberorigin2077__open_cyber_glove` |
| [Orbbec Astra ROS 2 color camera](playground/robots/ros2__ros_astra_camera/README.md) | hardware | R0 | fake | `openai4s lab add robots/ros2__ros_astra_camera` |
| [Ouster OS-x lidar ROS 2 driver](playground/robots/stevemacenski__ros2_ouster_drivers/README.md) | hardware | R0 | fake | `openai4s lab add robots/stevemacenski__ros2_ouster_drivers` |
| [PAMILA read-only middle-layer variable list](playground/labs/nsls2__pamila/README.md) | hardware | R0 | fake | `openai4s lab add labs/nsls2__pamila` |
| [Princeton Instruments PICam camera (ScopeFoundryHW.picam)](playground/labs/scopefoundry__hw_picam/README.md) | hardware | R1 | fake | `openai4s lab add labs/scopefoundry__hw_picam` |
| [Raspberry Pi Camera (raspicam2)](playground/robots/christianrauch__raspicam2_node/README.md) | hardware | R0 | fake | `openai4s lab add robots/christianrauch__raspicam2_node` |
| [Raspberry Pi camera JPEG stream (ros2_raspicam_node)](playground/robots/misterblue__ros2_raspicam_node/README.md) | hardware | R0 | fake | `openai4s lab add robots/misterblue__ros2_raspicam_node` |
| [rbot simulated 2-D LiDAR](playground/robots/rlxai__rbot/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/rlxai__rbot` |
| [RealSense ROS 2 camera](playground/robots/realsenseai__realsense-ros/README.md) | hardware | R0 | fake | `openai4s lab add robots/realsenseai__realsense-ros` |
| [RoboCam 3.1 camera (robocam.camera:Camera)](playground/labs/e-lab-sfsu__robocam3.1/README.md) | hardware | R1 | fake | `openai4s lab add labs/e-lab-sfsu__robocam3.1` |
| [ROS 2 USB camera images and calibration](playground/robots/klintan__ros2_usb_camera/README.md) | hardware | R0 | fake | `openai4s lab add robots/klintan__ros2_usb_camera` |
| [ROS 2 video streamer camera simulator](playground/robots/klintan__ros2_video_streamer/README.md) | simulated | R0 | fake, real simulator | `openai4s lab add robots/klintan__ros2_video_streamer` |
| [SICK scan2 ROS 2 laser scanner](playground/robots/nobleo__sick_scan2/README.md) | hardware | R0 | fake | `openai4s lab add robots/nobleo__sick_scan2` |
| [SICK sick_scan_xd LaserScan sensor](playground/robots/sickag__sick_scan_xd/README.md) | hardware | R0 | fake | `openai4s lab add robots/sickag__sick_scan_xd` |
| [SLS Mythen II detector (sls.client.Detector)](playground/labs/alba-synchrotron__sls-detector/README.md) | hardware | R1 | fake | `openai4s lab add labs/alba-synchrotron__sls-detector` |
| [Stereolabs ZED ROS 2 wrapper](playground/robots/stereolabs__zed-ros2-wrapper/README.md) | hardware | R0 | fake | `openai4s lab add robots/stereolabs__zed-ros2-wrapper` |
| [Thorlabs BC207/BC210 beam profiler (TLBC2.py)](playground/labs/thorlabs__light_analysis_examples/README.md) | hardware | R1 | fake | `openai4s lab add labs/thorlabs__light_analysis_examples` |
| [Thorlabs camera (pymodaq_plugins_pylablib_camera DAQ_2DViewer_ThorlabsPLL)](playground/labs/attolab__pymodaq_plugins_pylablib_camera/README.md) | hardware | R1 | fake | `openai4s lab add labs/attolab__pymodaq_plugins_pylablib_camera` |
| [Thorlabs DCC1545M camera (zscan-optical-system)](playground/labs/pythondev0__zscan-optical-system/README.md) | hardware | R0 | fake | `openai4s lab add labs/pythondev0__zscan-optical-system` |
| [Thorlabs DCx (UC480) camera (Instrumental UC480_Camera)](playground/labs/mabuchilab__instrumental/README.md) | hardware | R1 | fake | `openai4s lab add labs/mabuchilab__instrumental` |
| [TrackIMU ROS 2 IMU](playground/robots/klintan__ros2_track_imu/README.md) | hardware | R0 | fake | `openai4s lab add robots/klintan__ros2_track_imu` |
| [TwinCAT NC axis telemetry (ophyd-ads, read only)](playground/labs/pcdshub__ophyd-ads/README.md) | hardware | R0 | fake | `openai4s lab add labs/pcdshub__ophyd-ads` |
| [YDLIDAR ROS 2 laser scanner](playground/robots/adlink-ros__ydlidar_ros2/README.md) | hardware | R0 | fake | `openai4s lab add robots/adlink-ros__ydlidar_ros2` |

## Motion control

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [ASI MS-2000-500-CP stage controller (asi_MS_2000_500_CP.Controller)](playground/labs/amsikking__asi_ms_2000_500_cp/README.md) | hardware | R1 | fake | `openai4s lab add labs/amsikking__asi_ms_2000_500_cp` |
| [ChemKlipper CoreXY gantry (chem_klipper.devices.gantry:Gantry)](playground/labs/ombayley__chemklipper/README.md) | hardware | R2 | fake | `openai4s lab add labs/ombayley__chemklipper` |
| [DaMiao DM series CAN motor (DM_CAN.MotorControl)](playground/robots/cmjang__dm_control_python/README.md) | hardware | R1 | fake | `openai4s lab add robots/cmjang__dm_control_python` |
| [Flamingo stage position controller (PositionController)](playground/labs/uw-loci__flamingo_control/README.md) | hardware | R1 | fake | `openai4s lab add labs/uw-loci__flamingo_control` |
| [Franka TMR spine and battery ROS 2 interfaces](playground/robots/frankarobotics__franka_ros2/README.md) | hardware | R2 | fake | `openai4s lab add robots/frankarobotics__franka_ros2` |
| [ImSwitch2 Standa rotation mount](playground/labs/imswitch2__imswitch2/README.md) | hardware | R1 | fake | `openai4s lab add labs/imswitch2__imswitch2` |
| [Liquid-handling robot x-axis (sample stage)](playground/labs/ethanjli__liquid-handling-robotics/README.md) | hardware | R2 | fake | `openai4s lab add labs/ethanjli__liquid-handling-robotics` |
| [Motorized polarizer (knerlab SIM/AO microscope)](playground/labs/knerlab__sim_control_software/README.md) | hardware | R1 | fake | `openai4s lab add labs/knerlab__sim_control_software` |
| [NEJE laser 2 engraver controller (pyGraver serial protocol)](playground/labs/beniroquai__opentrons-microscope-platereader/README.md) | hardware | R3 | fake | `openai4s lab add labs/beniroquai__opentrons-microscope-platereader` |
| [New Focus Picomotor controller (newport.Controller)](playground/labs/bdhammel__python_newport_controller/README.md) | hardware | R1 | fake | `openai4s lab add labs/bdhammel__python_newport_controller` |
| [Newport 8742 picomotor controller](playground/labs/tgojname__picocontroller_gui/README.md) | hardware | R1 | fake | `openai4s lab add labs/tgojname__picocontroller_gui` |
| [Newport Agilis agUC2](playground/labs/lando1784__pyagilis/README.md) | hardware | R1 | fake | `openai4s lab add labs/lando1784__pyagilis` |
| [Newport ESP 301 stepper motion controller (esp.esp)](playground/labs/hrosiak__esp301/README.md) | hardware | R1 | fake | `openai4s lab add labs/hrosiak__esp301` |
| [Newport SMC100 motor controller (smc100_base.smc100)](playground/labs/jieunboy0516__newport-smc100-motor-controller-library---python/README.md) | hardware | R1 | fake | `openai4s lab add labs/jieunboy0516__newport-smc100-motor-controller-library---python` |
| [Newport SMC100 single-axis motion controller](playground/labs/freespace__pysmc100/README.md) | hardware | R1 | fake | `openai4s lab add labs/freespace__pysmc100` |
| [Newport SMC100 single-axis motion controller](playground/labs/pymodaq__pymodaq_plugins_newport/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_newport` |
| [Newport XPS motion controller (newportxps.NewportXPS)](playground/labs/pyepics__newportxps/README.md) | hardware | R1 | fake | `openai4s lab add labs/pyepics__newportxps` |
| [OpenUC2 ESP32 microscope stage](playground/labs/openuc2__imswitch/README.md) | hardware | R2 | fake | `openai4s lab add labs/openuc2__imswitch` |
| [OptoSigma GSC-02C delay stage (optosigma_gsc02c.GSC02C)](playground/labs/prr8691__optosigma-gsc02c-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/prr8691__optosigma-gsc02c-python` |
| [PI GCS2 stage controller (PyMoDAQ PIWrapper)](playground/labs/pymodaq__pymodaq_plugins_physik_instrumente/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_physik_instrumente` |
| [Pi Pico W stepper rotation axis (stepper_controller.PicoStepperController)](playground/labs/burhankarahasan__thorlabs-pico/README.md) | hardware | R1 | fake | `openai4s lab add labs/burhankarahasan__thorlabs-pico` |
| [SmarAct MCS2 controller channel (pymodaq_plugins_smaract)](playground/labs/pymodaq__pymodaq_plugins_smaract/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_smaract` |
| [StageController (Phytron stepper over serial)](playground/labs/simonmeersschaut__stagecontroller/README.md) | hardware | R1 | fake | `openai4s lab add labs/simonmeersschaut__stagecontroller` |
| [Standa rotation mount via ImSwitch (StandaMotor)](playground/labs/imswitch__imswitch/README.md) | hardware | R1 | fake | `openai4s lab add labs/imswitch__imswitch` |
| [Thorlabs APT motion controller (PyAPT)](playground/labs/mcleu__pyapt/README.md) | hardware | R1 | fake | `openai4s lab add labs/mcleu__pyapt` |
| [Thorlabs APT motor (thorlabs_apt.Motor)](playground/labs/qpit__thorlabs_apt/README.md) | hardware | R1 | fake | `openai4s lab add labs/qpit__thorlabs_apt` |
| [Thorlabs APT piezo channel (interface.module.Module)](playground/labs/solgaardlab__apt_piezo/README.md) | hardware | R1 | fake | `openai4s lab add labs/solgaardlab__apt_piezo` |
| [Thorlabs APT stage (Thorpy)](playground/labs/unine-chyn__thorpy/README.md) | hardware | R1 | fake | `openai4s lab add labs/unine-chyn__thorpy` |
| [Thorlabs APT stage controller (pyapt)](playground/labs/freespace__pyapt/README.md) | hardware | R1 | fake | `openai4s lab add labs/freespace__pyapt` |
| [Thorlabs APT stage controller (pystage-apt)](playground/labs/kzhao1228__pystage_apt/README.md) | hardware | R1 | fake | `openai4s lab add labs/kzhao1228__pystage_apt` |
| [Thorlabs Elliptec rotation stage (elliptec.rotation.Motor)](playground/labs/cdbaird__tl-rotation-control/README.md) | hardware | R1 | fake | `openai4s lab add labs/cdbaird__tl-rotation-control` |
| [Thorlabs Kinesis brushless DC motor controller channel](playground/labs/pymodaq__pymodaq_plugins_thorlabs/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_thorlabs` |
| [Thorlabs Kinesis motor controller (pylablib KinesisMotor)](playground/labs/alexshkarin__pylablib/README.md) | hardware | R1 | fake | `openai4s lab add labs/alexshkarin__pylablib` |
| [Thorlabs MCM3000 series 3-axis controller](playground/labs/amsikking__thorlabs_mcm3000/README.md) | hardware | R1 | fake | `openai4s lab add labs/amsikking__thorlabs_mcm3000` |
| [Thorlabs TPZ001 piezo controller (piezo.PiezoController)](playground/labs/azdagkas__kinesis-piezo/README.md) | hardware | R1 | fake | `openai4s lab add labs/azdagkas__kinesis-piezo` |
| [Zaber microscopy stage (pymista.ZaberStage)](playground/labs/wetenschaap__pymista/README.md) | hardware | R1 | fake | `openai4s lab add labs/wetenschaap__pymista` |
| [Zaber serial axis (zaber.serial.ascii.AsciiAxis)](playground/labs/ksunden__zaber.serial/README.md) | hardware | R1 | fake | `openai4s lab add labs/ksunden__zaber.serial` |
| [Zaber stage (zaber_device.ZaberStage)](playground/labs/janelia-python__zaber_device_python/README.md) | hardware | R1 | fake | `openai4s lab add labs/janelia-python__zaber_device_python` |
| [Zaber X-ADR130 XY microscope stage](playground/labs/amsikking__zaber_x_adr130/README.md) | hardware | R1 | fake | `openai4s lab add labs/amsikking__zaber_x_adr130` |
| [Zolix ZC300 XYR sample stage (talos.hal.devices.zolix:ZolixXYRStage)](playground/labs/lewbert__talos-2d-transfer/README.md) | hardware | R2 | fake | `openai4s lab add labs/lewbert__talos-2d-transfer` |

## Robot arms and grippers

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [Anki Cozmo robot (cozmo.robot.Robot)](playground/robots/anki__cozmo-python-sdk/README.md) | hardware | R1 | fake | `openai4s lab add robots/anki__cozmo-python-sdk` |
| [Anycubic i3 Mega pipettebot gantry](playground/labs/qte77__i3mega-pipettebot/README.md) | hardware | R2 | fake | `openai4s lab add labs/qte77__i3mega-pipettebot` |
| [BCR 7-DOF arm](playground/robots/blackcoffeerobotics__bcr_arm/README.md) | simulated | R2 | fake | `openai4s lab add robots/blackcoffeerobotics__bcr_arm` |
| [cambel ur_gripper_gz Hand-E gz-sim bringup](playground/robots/cambel__ur3/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/cambel__ur3` |
| [CubOS gantry (cubos.gantry.gantry:Gantry)](playground/labs/ursa-laboratories__cubos/README.md) | hardware | R2 | fake | `openai4s lab add labs/ursa-laboratories__cubos` |
| [Digital Dream Labs Cozmo (pycozmo.Client)](playground/robots/zayfod__pycozmo/README.md) | hardware | R1 | fake | `openai4s lab add robots/zayfod__pycozmo` |
| [Dobot V4 series arm (TCP/IP Python SDK)](playground/robots/dobot-arm__tcp-ip-python-v4/README.md) | hardware | R2 | fake | `openai4s lab add robots/dobot-arm__tcp-ip-python-v4` |
| [Festo FPosBAPI gantry (FPosBAPIClient)](playground/labs/festo-se__festo-dev-applied-motion/README.md) | hardware | R2 | fake | `openai4s lab add labs/festo-se__festo-dev-applied-motion` |
| [Franka Emika Panda simulated hand](playground/robots/justagist__panda_simulator/README.md) | simulated | R2 | fake | `openai4s lab add robots/justagist__panda_simulator` |
| [Franka Hand (libfranka-sim)](playground/robots/barisyazici__libfranka-sim/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/barisyazici__libfranka-sim` |
| [Franka Hand ROS 1 gripper](playground/robots/frankarobotics__franka_ros/README.md) | hardware | R2 | fake | `openai4s lab add robots/frankarobotics__franka_ros` |
| [ISARA sample automounter (AuntISARAApp)](playground/labs/michel4j__aunt-isara/README.md) | hardware | R2 | fake | `openai4s lab add labs/michel4j__aunt-isara` |
| [itheima1 mcp_robot six-servo arm (ServoControllerStandalone)](playground/robots/itheima1__mcp_robot/README.md) | hardware | R2 | fake | `openai4s lab add robots/itheima1__mcp_robot` |
| [Kinova Kortex ROS 1 base stop services](playground/robots/kinovarobotics__ros_kortex/README.md) | hardware | R2 | fake | `openai4s lab add robots/kinovarobotics__ros_kortex` |
| [KUKA KR 16-2 via KUKAVARPROXY (KUKAVARPROXY_communication.KUKA)](playground/robots/akselov__digital-twin-opcua/README.md) | hardware | R2 | fake | `openai4s lab add robots/akselov__digital-twin-opcua` |
| [LTAMP simulated PR2 (PyBullet PBController)](playground/robots/caelan__ltamp/README.md) | simulated | R1 | fake | `openai4s lab add robots/caelan__ltamp` |
| [OpenLH liquid handler (uArm Swift Pro)](playground/labs/idc-milab__openlh/README.md) | hardware | R2 | fake | `openai4s lab add labs/idc-milab__openlh` |
| [Opentrons Flex motion controller (FlexMotionController)](playground/labs/accelerationconsortium__opentrons-flex/README.md) | hardware | R2 | fake | `openai4s lab add labs/accelerationconsortium__opentrons-flex` |
| [Opentrons OT-2 motion controller (OT2MotionController)](playground/labs/accelerationconsortium__opentrons-ot2/README.md) | hardware | R2 | fake | `openai4s lab add labs/accelerationconsortium__opentrons-ot2` |
| [Panda active-inference simulation](playground/robots/cpezzato__panda_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/cpezzato__panda_simulation` |
| [Panda arm in Gazebo simulation](playground/robots/erdalpekel__panda_simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/erdalpekel__panda_simulation` |
| [Panda Gazebo arm](playground/robots/rickstaa__panda-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/rickstaa__panda-gazebo` |
| [PF400 arm through ad-sdl pf400_module_ros](playground/labs/ad-sdl__pf400_module_ros/README.md) | hardware | R2 | fake | `openai4s lab add labs/ad-sdl__pf400_module_ros` |
| [Science Jubilee motion platform (science_jubilee.Machine.Machine)](playground/labs/machineagency__science-jubilee/README.md) | hardware | R2 | fake | `openai4s lab add labs/machineagency__science-jubilee` |
| [SDL Gazebo mobile manipulator (UR5e arm)](playground/labs/ad-sdl__sdl-simulation/README.md) | simulated | R2 | fake | `openai4s lab add labs/ad-sdl__sdl-simulation` |
| [Shadow Smart Grasping Sandbox](playground/robots/shadow-robot__smart_grasping_sandbox/README.md) | simulated | R2 | fake | `openai4s lab add robots/shadow-robot__smart_grasping_sandbox` |
| [SmarAct SmarPod hexapod (gh.bsh90/smarpod-ophyd SmarSignal)](playground/labs/bsh90__smarpod-ophyd/README.md) | hardware | R2 | fake | `openai4s lab add labs/bsh90__smarpod-ophyd` |
| [UFACTORY xArm 7 (xarm.XArmAPI)](playground/robots/xarm-developer__xarm-python-sdk/README.md) | hardware | R2 | fake | `openai4s lab add robots/xarm-developer__xarm-python-sdk` |
| [Universal Robots arm (ur_interface.ur:UR)](playground/labs/ad-sdl__ur_module/README.md) | hardware | R2 | fake | `openai4s lab add labs/ad-sdl__ur_module` |
| [Universal Robots ROS 2 dashboard client](playground/robots/universalrobots__universal_robots_ros2_driver/README.md) | hardware | R2 | fake | `openai4s lab add robots/universalrobots__universal_robots_ros2_driver` |
| [UR10e arm (fake hardware)](playground/robots/qdeyna__ur10e_2f140_topic_based_ros2_control/README.md) | simulated | R2 | fake | `openai4s lab add robots/qdeyna__ur10e_2f140_topic_based_ros2_control` |
| [UR5 vacuum gripper array (Gazebo)](playground/robots/lihuang3__ur5_ros-gazebo/README.md) | simulated | R2 | fake | `openai4s lab add robots/lihuang3__ur5_ros-gazebo` |
| [UR5LegoVision UR5 ROS 1 arm](playground/robots/anhtuduong__ur5legovision/README.md) | simulated | R2 | fake | `openai4s lab add robots/anhtuduong__ur5legovision` |
| [Uthira SCARA/RRP robot simulation](playground/robots/uthiras__scara_robot_ros2/README.md) | simulated | R2 | fake | `openai4s lab add robots/uthiras__scara_robot_ros2` |
| [Yahboom ROSMASTER M3 Pro](playground/robots/strands-labs__robots/README.md) | hardware | R2 | fake | `openai4s lab add robots/strands-labs__robots` |
| [Zaber multiaxis linear slides (pyzaber)](playground/labs/hgomersall__pyzaber/README.md) | hardware | R2 | fake | `openai4s lab add labs/hgomersall__pyzaber` |

## Liquid handling and fluidics

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [Cetoni Nemesys V4 syringe pump](playground/labs/bennomeier__cetoni/README.md) | hardware | R2 | fake | `openai4s lab add labs/bennomeier__cetoni` |
| [CHEMYX syringe pump](playground/labs/cukelarter__chemyx-syringe-pump/README.md) | hardware | R2 | fake | `openai4s lab add labs/cukelarter__chemyx-syringe-pump` |
| [Festo pressure-over-liquid instrument (FluidControlSession)](playground/labs/festo-se__festo-dev-fluid-control/README.md) | hardware | R2 | fake | `openai4s lab add labs/festo-se__festo-dev-fluid-control` |
| [Fish Sorter pneumatic valve controller (Wago, Modbus TCP)](playground/labs/czbiohub-sf__python-fish-sorter/README.md) | hardware | R2 | fake | `openai4s lab add labs/czbiohub-sf__python-fish-sorter` |
| [Hamilton liquid handler (pyhamilton.HamiltonInterface)](playground/labs/dgretton__pyhamilton/README.md) | hardware | R2 | fake | `openai4s lab add labs/dgretton__pyhamilton` |
| [Hamilton STARlet digital twin (star_sim.RobotEnv, PyLabRobot ChatterBox)](playground/labs/oelemento__star-sim/README.md) | simulated | R2 | fake | `openai4s lab add labs/oelemento__star-sim` |
| [Harvard Apparatus Microliter OEM syringe pump (pymupump.Microliter)](playground/labs/rk-exxec__pymupump/README.md) | hardware | R2 | fake | `openai4s lab add labs/rk-exxec__pymupump` |
| [Harvard Apparatus OEM syringe pump](playground/labs/drkirkm__syringepump/README.md) | hardware | R2 | fake | `openai4s lab add labs/drkirkm__syringepump` |
| [Harvard Apparatus OEM syringe pump (Model 44)](playground/labs/bgamari__harvard-syringe-pump/README.md) | hardware | R2 | fake | `openai4s lab add labs/bgamari__harvard-syringe-pump` |
| [Harvard PHD 2000 syringe pump (Model 44)](playground/labs/matteobroketa__harvard_pump_diy_control/README.md) | hardware | R2 | fake | `openai4s lab add labs/matteobroketa__harvard_pump_diy_control` |
| [Harvard PHD 2000 syringe pump (pumpy.PHD2000)](playground/labs/tomwphillips__pumpy/README.md) | hardware | R2 | fake | `openai4s lab add labs/tomwphillips__pumpy` |
| [Harvard PHD 2000 syringe pump (pumpy3.Pump2000)](playground/labs/iridiumwastaken__pumpy3/README.md) | hardware | R2 | fake | `openai4s lab add labs/iridiumwastaken__pumpy3` |
| [KDS Gemini 88 Plus dual-rate syringe pump](playground/labs/phamdangnguyen__-control-kds-gemini-88-plus-dual-rate-syringe-pump-using-python-and-serial/README.md) | hardware | R2 | fake | `openai4s lab add labs/phamdangnguyen__-control-kds-gemini-88-plus-dual-rate-syringe-pump-using-python-and-serial` |
| [Masterflex Ismatec Reglo ICC peristaltic pump](playground/labs/czbiohub-sf__reglo-icc-pump-control/README.md) | hardware | R2 | fake | `openai4s lab add labs/czbiohub-sf__reglo-icc-pump-control` |
| [New Era NE-500 syringe pump](playground/labs/clarklabucb__newerapumps_python3/README.md) | hardware | R2 | fake | `openai4s lab add labs/clarklabucb__newerapumps_python3` |
| [New Era NE-500/501 syringe pump](playground/labs/romerolab__syringe-pump-controller/README.md) | hardware | R2 | fake | `openai4s lab add labs/romerolab__syringe-pump-controller` |
| [New Era syringe pump (nesp-lib Pump)](playground/labs/florian-lapp__nesp-lib-py/README.md) | hardware | R2 | fake | `openai4s lab add labs/florian-lapp__nesp-lib-py` |
| [New Era SyringeONE NE-1000 syringe pump (syrpp.SyrPump)](playground/labs/yuanxun-yx__syrpp/README.md) | hardware | R2 | fake | `openai4s lab add labs/yuanxun-yx__syrpp` |
| [NSLS-II CHX syringe pump controller](playground/labs/nsls-ii-chx__syringe_pump_controller/README.md) | hardware | R2 | fake | `openai4s lab add labs/nsls-ii-chx__syringe_pump_controller` |
| [Opentrons OT-2 (HTTP wrapper)](playground/labs/steiva__opentrons-ot2-http-python-wrapper/README.md) | hardware | R2 | fake | `openai4s lab add labs/steiva__opentrons-ot2-http-python-wrapper` |
| [Opentrons OT-2 liquid handler (ot2_interface.OT2_Driver)](playground/labs/ad-sdl__ot2_module/README.md) | hardware | R2 | fake | `openai4s lab add labs/ad-sdl__ot2_module` |
| [Opentrons OT-2 through galago-tools' Ot2Driver](playground/labs/sciencecorp__galago-tools/README.md) | hardware | R2 | fake | `openai4s lab add labs/sciencecorp__galago-tools` |
| [Runze syringe pump](playground/labs/deepmodeling__uni-lab-os/README.md) | hardware | R2 | fake | `openai4s lab add labs/deepmodeling__uni-lab-os` |
| [Runze ZSB-SY01B multichannel syringe pump](playground/labs/allenneuraldynamics__runze-control/README.md) | hardware | R2 | fake | `openai4s lab add labs/allenneuraldynamics__runze-control` |
| [SPAMB syringe pump (Chemyx Fusion 4000-X, PumpController)](playground/labs/jasegehring__spamb/README.md) | hardware | R2 | fake | `openai4s lab add labs/jasegehring__spamb` |
| [Syringe pump over serial (ctrl-syringe-pumps)](playground/labs/giansimone__ctrl-syringe-pumps/README.md) | hardware | R2 | fake | `openai4s lab add labs/giansimone__ctrl-syringe-pumps` |
| [Tecan Cavro XCalibur D syringe pump](playground/labs/benpruitt__tecancavro/README.md) | hardware | R2 | fake | `openai4s lab add labs/benpruitt__tecancavro` |
| [Tecan Fluent liquid handler](playground/labs/fredrik-qi__fork_fluent_sila2_connector/README.md) | hardware | R2 | fake | `openai4s lab add labs/fredrik-qi__fork_fluent_sila2_connector` |
| [Tecan Fluent liquid handler through FluentControl (tecan_fluent.tecan_ctrl.Tecan)](playground/labs/angli339__tecan-fluent-api/README.md) | hardware | R2 | fake | `openai4s lab add labs/angli339__tecan-fluent-api` |
| [Tecan FluentControl liquid handler (fluent_control_automation.FluentControlClient)](playground/labs/aaronslaff__tecan_fluentcontrol/README.md) | hardware | R2 | fake | `openai4s lab add labs/aaronslaff__tecan_fluentcontrol` |
| [Tricontinent C3000 syringe pump (pycont.C3000Controller)](playground/labs/croningp__pycont/README.md) | hardware | R2 | fake | `openai4s lab add labs/croningp__pycont` |
| [Tricontinent C3000 syringe pump (PyLabware)](playground/labs/croningp__pylabware/README.md) | hardware | R2 | fake | `openai4s lab add labs/croningp__pylabware` |
| [ZEUS liquid-handling module (zeus.ZeusModule)](playground/labs/nicholasmorrow__zeus/README.md) | hardware | R2 | fake | `openai4s lab add labs/nicholasmorrow__zeus` |

## Optics and microscopy

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [AlphANOV PDM laser source (pypdm.pdm:PDM)](playground/labs/ledger-donjon__pypdm/README.md) | hardware | R2 | fake | `openai4s lab add labs/ledger-donjon__pypdm` |
| [ARI M1 mirror section (ari_sxn_common, read only)](playground/labs/nsls-ii-ari__ari_sxn_common/README.md) | hardware | R0 | fake | `openai4s lab add labs/nsls-ii-ari__ari_sxn_common` |
| [ASI MS-2000 motorised stage (navigate.MS2000Stage)](playground/labs/thedeanlab__navigate/README.md) | hardware | R1 | fake | `openai4s lab add labs/thedeanlab__navigate` |
| [BASF pyTEM TEM interface (pyTEM.Interface.Interface)](playground/labs/basf__pytem/README.md) | hardware | R3 | fake | `openai4s lab add labs/basf__pytem` |
| [Chilas Atlas/Comet tunable laser (pychilaslasers.laser:Laser)](playground/labs/chilaslasers__pychilaslasers/README.md) | hardware | R2 | fake | `openai4s lab add labs/chilaslasers__pychilaslasers` |
| [Cobolt laser (microscope.lights.cobolt:CoboltLaser)](playground/labs/python-microscope__microscope/README.md) | hardware | R2 | fake | `openai4s lab add labs/python-microscope__microscope` |
| [Cobolt laser (PythonMicroscope)](playground/labs/biologytools__bioimager/README.md) | hardware | R3 | fake | `openai4s lab add labs/biologytools__bioimager` |
| [Dino-Lite AM7515 USB microscope (dnx64.DNX64)](playground/labs/williamtsalter__fielddinomicroscopy/README.md) | hardware | R1 | fake | `openai4s lab add labs/williamtsalter__fielddinomicroscopy` |
| [Dino-Lite UVC LED control (dinoliteuvccontrol.DinoLiteUVCControl)](playground/labs/miked63017__dinolite_uvc_led_control/README.md) | hardware | R1 | fake | `openai4s lab add labs/miked63017__dinolite_uvc_led_control` |
| [DTMicroscope TEM client (DTMicroscope.base.twisted_client.TEMClient)](playground/labs/pycroscopy__dtmicroscope/README.md) | hardware | R1 | fake | `openai4s lab add labs/pycroscopy__dtmicroscope` |
| [fibsem-os remote fluorescence microscope](playground/labs/fibsem-os__fibsem-os/README.md) | hardware | R1 | fake | `openai4s lab add labs/fibsem-os__fibsem-os` |
| [Fisba ReadyBeam multicolor laser module](playground/labs/complight__fisbareadybeam/README.md) | hardware | R2 | fake | `openai4s lab add labs/complight__fisbareadybeam` |
| [Lambda Physik LPX 200 laser](playground/labs/andrewvp41__lambda-physik-lpx200-lasercontroller/README.md) | hardware | R3 | fake | `openai4s lab add labs/andrewvp41__lambda-physik-lpx200-lasercontroller` |
| [Leica LASAF CAM server (leicacam.CAM)](playground/labs/martinhjelmare__leicacam/README.md) | hardware | R1 | fake | `openai4s lab add labs/martinhjelmare__leicacam` |
| [MagScope focus motor (magscope.PythonMicroscopeFocusMotor)](playground/labs/7jameslondon__magscope/README.md) | hardware | R1 | fake | `openai4s lab add labs/7jameslondon__magscope` |
| [Newport 1918-C optical power meter (newport_1918c.Newport_1918c)](playground/labs/plasmon360__python_newport_1918_powermeter/README.md) | hardware | R1 | fake | `openai4s lab add labs/plasmon360__python_newport_1918_powermeter` |
| [Nikon Ti2-E microscope (nikon.microscope:MicroscopeDevice)](playground/labs/slietar__nikon/README.md) | hardware | R1 | fake | `openai4s lab add labs/slietar__nikon` |
| [Nion STEM instrument (nion.device_kit.InstrumentDevice:Instrument)](playground/labs/nion-software__nionswift-instrumentation-kit/README.md) | hardware | R3 | fake | `openai4s lab add labs/nion-software__nionswift-instrumentation-kit` |
| [Octoaxes 7-axis microscope stage](playground/labs/veerwang__octoaxes/README.md) | hardware | R1 | fake | `openai4s lab add labs/veerwang__octoaxes` |
| [OpenFlexure Microscope (openflexure_microscope.microscope:Microscope)](playground/labs/rwb27__openflexure_microscope_software/README.md) | hardware | R1 | fake | `openai4s lab add labs/rwb27__openflexure_microscope_software` |
| [OpenFlexure Motor Board stage](playground/labs/rwb27__openflexure_nano_motor_controller/README.md) | hardware | R1 | fake | `openai4s lab add labs/rwb27__openflexure_nano_motor_controller` |
| [PerkinElmer Opera Phenix (PhenixImager SiLA 2 feature)](playground/labs/anguyen-23__sila-testing/README.md) | hardware | R2 | fake | `openai4s lab add labs/anguyen-23__sila-testing` |
| [PicoQuant Luminosa through LumiPy Measurement](playground/labs/picoquant__lumipy/README.md) | hardware | R2 | fake | `openai4s lab add labs/picoquant__lumipy` |
| [ScanImage remote control (py_json_client.ScanimageTcpipClient)](playground/labs/histedlab__scanimage-python-control/README.md) | hardware | R1 | fake | `openai4s lab add labs/histedlab__scanimage-python-control` |
| [Scanning SQUID microscope: Attocube coarse positioning (scanning-squid)](playground/labs/moler-group__scanning-squid/README.md) | hardware | R2 | fake | `openai4s lab add labs/moler-group__scanning-squid` |
| [Thorlabs Elliptec shutter (elliptec.Shutter)](playground/labs/roesel__elliptec/README.md) | hardware | R2 | fake | `openai4s lab add labs/roesel__elliptec` |
| [Thorlabs PM100D optical power meter (QCoDeS contrib driver)](playground/labs/qcodes__qcodes_contrib_drivers/README.md) | hardware | R1 | fake | `openai4s lab add labs/qcodes__qcodes_contrib_drivers` |
| [Toptica DLCpro laser controller (dlccontrol.DLCcontrol)](playground/labs/asvela__dlc-control/README.md) | hardware | R3 | fake | `openai4s lab add labs/asvela__dlc-control` |
| [Vortran Stradus laser (copylot VortranLaser)](playground/labs/czbiohub-sf__copylot/README.md) | hardware | R2 | fake | `openai4s lab add labs/czbiohub-sf__copylot` |
| [XIA PFCU-4 filter set and shutter controller](playground/labs/tiagocoutinho__xia-pfcu/README.md) | hardware | R2 | fake | `openai4s lab add labs/tiagocoutinho__xia-pfcu` |
| [Zeiss ZEN blue microscope (microscope_automation ConnectMicroscope)](playground/labs/aics-int__microscope_automation/README.md) | hardware | R1 | fake | `openai4s lab add labs/aics-int__microscope_automation` |

## Mobile robots

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [ADAMSim ADAM mobile base](playground/robots/mobile-robots-group-uc3m__adamsim/README.md) | simulated | R2 | fake | `openai4s lab add robots/mobile-robots-group-uc3m__adamsim` |
| [Astrobee free-flyer (ROS 1)](playground/robots/nasa__astrobee/README.md) | simulated | R2 | fake | `openai4s lab add robots/nasa__astrobee` |
| [AuNa Gazebo Ackermann race car](playground/robots/harunteper__auna/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/harunteper__auna` |
| [AVIS Engine car (avisengine.Car)](playground/robots/avisengine__avis-engine-python-api/README.md) | simulated | R1 | fake | `openai4s lab add robots/avisengine__avis-engine-python-api` |
| [Boston Dynamics Spot (bosdyn.client.robot.Robot)](playground/robots/boston-dynamics__spot-sdk/README.md) | hardware | R2 | fake | `openai4s lab add robots/boston-dynamics__spot-sdk` |
| [Crazyflie 2.x (CrazyFlyt DroneController)](playground/robots/jjshoots__crazyflyt/README.md) | hardware | R2 | fake | `openai4s lab add robots/jjshoots__crazyflyt` |
| [Duke Humanoid V1 (biped_controller.BipedController)](playground/robots/generalroboticslab__dukehumanoidhardwarecontrol/README.md) | hardware | R2 | fake | `openai4s lab add robots/generalroboticslab__dukehumanoidhardwarecontrol` |
| [linorobot2 Gazebo mobile-base environment](playground/robots/linorobot__linorobot2/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/linorobot__linorobot2` |
| [MindSpaceInc Spot Mini MuJoCo ROS 2 simulator](playground/robots/mindspaceinc__spot-mujoco-ros2/README.md) | simulated | R2 | fake | `openai4s lab add robots/mindspaceinc__spot-mujoco-ros2` |
| [MRS Crazyflies cf_1 velocity interface](playground/robots/larics__mrs_crazyflies/README.md) | simulated | R2 | fake | `openai4s lab add robots/larics__mrs_crazyflies` |
| [MVSim vehicle through MVSim's services](playground/robots/mrpt__mvsim/README.md) | simulated | R2 | fake | `openai4s lab add robots/mrpt__mvsim` |
| [Petoi OpenCat quadruped](playground/robots/petoicamp__opencat-quadruped-robot/README.md) | hardware | R2 | fake | `openai4s lab add robots/petoicamp__opencat-quadruped-robot` |
| [ROBOTIS TurtleBot3 mobile base](playground/robots/robotis-git__turtlebot3/README.md) | hardware | R2 | fake | `openai4s lab add robots/robotis-git__turtlebot3` |
| [ros2-amr-simulation differential-drive base](playground/robots/karthik0497__ros2-amr-simulation/README.md) | simulated | R2 | fake | `openai4s lab add robots/karthik0497__ros2-amr-simulation` |
| [Spot quadruped in an Ignition/Gazebo ROS 2 simulation](playground/robots/justyx404__spot_gazebo_ros2/README.md) | simulated | R2 | fake, real simulator | `openai4s lab add robots/justyx404__spot_gazebo_ros2` |
| [Temi robot (temi.api:Temi)](playground/robots/tongji-cdi__temi/README.md) | hardware | R2 | fake | `openai4s lab add robots/tongji-cdi__temi` |
| [Unitree GO1 Gazebo simulation](playground/robots/atharva-05__unitree_ros2_sim/README.md) | simulated | R2 | fake | `openai4s lab add robots/atharva-05__unitree_ros2_sim` |
| [Unitree Go2 (Go2Py GO2Real)](playground/robots/machines-in-motion__go2py/README.md) | hardware | R2 | fake | `openai4s lab add robots/machines-in-motion__go2py` |
| [Webots ROS 2 Spot simulation](playground/robots/maskor__webots_ros2_spot/README.md) | simulated | R2 | fake | `openai4s lab add robots/maskor__webots_ros2_spot` |
| [will0103 ROS 2 mobile manipulator simulation](playground/robots/will0103__ros2-mobile-manipulator/README.md) | simulated | R2 | fake | `openai4s lab add robots/will0103__ros2-mobile-manipulator` |
| [XTDrone typhoon_h480_0 position bridge](playground/robots/robin-shaun__xtdrone/README.md) | simulated | R2 | fake | `openai4s lab add robots/robin-shaun__xtdrone` |

## Thermal and process control

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [Cetus PCR low-cost thermocycler (functions.ArduinoPCR)](playground/labs/cetuspcr__cetus-pcr/README.md) | hardware | R2 | fake | `openai4s lab add labs/cetuspcr__cetus-pcr` |
| [Cryo-con 34 temperature controller (PICA Cryocon34Backend)](playground/labs/prathameshnium__pica-python-instrument-control-and-automation/README.md) | hardware | R2 | fake | `openai4s lab add labs/prathameshnium__pica-python-instrument-control-and-automation` |
| [CryoCon temperature controller (cryocon.CryoCon)](playground/labs/tiagocoutinho__cryocon/README.md) | hardware | R0 | fake | `openai4s lab add labs/tiagocoutinho__cryocon` |
| [GE Druck Pace pressure controller (gepace.Pace)](playground/labs/tiagocoutinho__gepace/README.md) | hardware | R2 | fake | `openai4s lab add labs/tiagocoutinho__gepace` |
| [HelixCycler OT thermocycler (tc_send_code.HardwareController)](playground/labs/helixworks-technologies__helixcycler/README.md) | hardware | R2 | fake | `openai4s lab add labs/helixworks-technologies__helixcycler` |
| [IKA RCT digital 5 hotplate and magnetic stirrer (Minerva RCTDigital5)](playground/labs/bamresearch__mapz_at_bam/README.md) | hardware | R2 | fake | `openai4s lab add labs/bamresearch__mapz_at_bam` |
| [IKA RET Control Visc hotplate stirrer](playground/labs/croningp__chemputersoftware/README.md) | hardware | R2 | fake | `openai4s lab add labs/croningp__chemputersoftware` |
| [IKA RET control-visc hotplate stirrer](playground/labs/kist-csrc__batchsynthesismodule/README.md) | hardware | R2 | fake | `openai4s lab add labs/kist-csrc__batchsynthesismodule` |
| [INHECO SCILA CO2 incubator (ihcWrappers.scila.ScilaWrapper)](playground/labs/f9r__ihcpmslib-wrappers/README.md) | hardware | R2 | fake | `openai4s lab add labs/f9r__ihcpmslib-wrappers` |
| [JULABO circulator (julabo.JulaboCF)](playground/labs/tiagocoutinho__julabo/README.md) | hardware | R2 | fake | `openai4s lab add labs/tiagocoutinho__julabo` |
| [Lake Shore 336 temperature controller (epics-device-lib ls336 DeviceConnection)](playground/labs/jdmax__epics-device-lib/README.md) | hardware | R2 | fake | `openai4s lab add labs/jdmax__epics-device-lib` |
| [Lake Shore 336 temperature controller (QCoDeS VisaInstrument)](playground/labs/msuarezrodriguez__python-instrument-control/README.md) | hardware | R2 | fake | `openai4s lab add labs/msuarezrodriguez__python-instrument-control` |
| [Lake Shore Model 218 temperature monitor (devices.ls218.DeviceConnection)](playground/labs/jdmax__pt-atarg/README.md) | hardware | R1 | fake | `openai4s lab add labs/jdmax__pt-atarg` |
| [Lake Shore Model 332 temperature controller](playground/labs/daanwielens__research-python/README.md) | hardware | R2 | fake | `openai4s lab add labs/daanwielens__research-python` |
| [nebPod NPX rig controller (nebPod.Controller)](playground/labs/nbush257__pyexpcontrol/README.md) | hardware | R3 | fake | `openai4s lab add labs/nbush257__pyexpcontrol` |
| [NSLS-II SST ADR cryostat (caproto EPICS IOC, read only)](playground/labs/nsls-ii-sst__caproto_cryostat/README.md) | hardware | R0 | fake | `openai4s lab add labs/nsls-ii-sst__caproto_cryostat` |
| [Ocean Optics QE65000/QE65Pro TEC](playground/labs/ap--__python-oceanoptics/README.md) | hardware | R2 | fake | `openai4s lab add labs/ap--__python-oceanoptics` |
| [openreactor RLHT heater slice (openreactor.rlht.RlhtSlice)](playground/labs/uwo-fast__openreactor/README.md) | hardware | R2 | fake | `openai4s lab add labs/uwo-fast__openreactor` |
| [Opentrons Temp Deck Gen 3](playground/labs/opentrons__opentrons-modules/README.md) | hardware | R2 | fake | `openai4s lab add labs/opentrons__opentrons-modules` |
| [Oxford Instruments Mercury iTC temperature controller (PSI Bluesky4)](playground/labs/kajalbiju__psi_bluesky_backend/README.md) | hardware | R2 | fake | `openai4s lab add labs/kajalbiju__psi_bluesky_backend` |
| [Thorlabs MTD415T temperature controller](playground/labs/nelsond__thorlabs-mtd415t/README.md) | hardware | R0 | fake | `openai4s lab add labs/nelsond__thorlabs-mtd415t` |

## Spectroscopy

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [Acton spectrometer (acton_spec_interface:ActonSpectrometer)](playground/labs/scopefoundry__hw_acton_spec/README.md) | hardware | R1 | fake | `openai4s lab add labs/scopefoundry__hw_acton_spec` |
| [Ando AQ-6315A optical spectrum analyzer](playground/labs/christofferkrook__laserphysics_devices/README.md) | hardware | R1 | fake | `openai4s lab add labs/christofferkrook__laserphysics_devices` |
| [CLSLab:Light NeoPixel + AS7341 (nonwireless serial)](playground/labs/sparks-baird__self-driving-lab-demo/README.md) | hardware | R1 | fake | `openai4s lab add labs/sparks-baird__self-driving-lab-demo` |
| [Gigahertz-Optik CSS45 spectral sensor (pycss45.CSS45)](playground/labs/xylophoneengine__pycss45/README.md) | hardware | R0 | fake | `openai4s lab add labs/xylophoneengine__pycss45` |
| [Ocean Insight spectrometer (PyMoDAQ Omnidriver plugin)](playground/labs/pymodaq__pymodaq_plugins_oceaninsight/README.md) | hardware | R1 | fake | `openai4s lab add labs/pymodaq__pymodaq_plugins_oceaninsight` |
| [Ocean Optics spectrometer (python-seabreeze Spectrometer)](playground/labs/ap--__python-seabreeze/README.md) | hardware | R1 | fake | `openai4s lab add labs/ap--__python-seabreeze` |
| [SparkFun Triad AS7265x spectrometer](playground/labs/liamsgithub__as7265x-spectrometer/README.md) | hardware | R1 | fake | `openai4s lab add labs/liamsgithub__as7265x-spectrometer` |
| [SpectraMax plate reader (spectramax.Spectramax)](playground/labs/gormleylab__spectramax/README.md) | hardware | R2 | fake | `openai4s lab add labs/gormleylab__spectramax` |
| [TCD1304 linear CCD (TCD1304Rev2Controller)](playground/labs/drmcnelson__linear-ccd-with-ltspice-kicad-firmware-and-python-library/README.md) | hardware | R0 | fake | `openai4s lab add labs/drmcnelson__linear-ccd-with-ltspice-kicad-firmware-and-python-library` |
| [TCD1304 linear CCD on a PSLab (open-spectrometer-python)](playground/labs/opntec__open-spectrometer-python/README.md) | hardware | R1 | fake | `openai4s lab add labs/opntec__open-spectrometer-python` |
| [Thermo Fisher NanoDrop 1000 spectrophotometer (Code/nanodrop.py:NanoDrop1000)](playground/labs/jordvl__pylabrobot-open-science-nd1000/README.md) | hardware | R1 | fake | `openai4s lab add labs/jordvl__pylabrobot-open-science-nd1000` |
| [Thorlabs compact spectrometer (pyCCT SpectrometerWrapper)](playground/labs/hslarson__speck-lab-goniometer/README.md) | hardware | R1 | fake | `openai4s lab add labs/hslarson__speck-lab-goniometer` |
| [Wasatch Photonics FID spectrometer (wasatch.FeatureIdentificationDevice)](playground/labs/wasatchphotonics__wasatch.py/README.md) | hardware | R2 | fake | `openai4s lab add labs/wasatchphotonics__wasatch.py` |

## Other devices

| Device | Mode | Risk | Checked on | Install |
| --- | --- | --- | --- | --- |
| [APO 1m Ash Dome rotation (ASCOM Alpaca dome server)](playground/labs/holtzmanjon__apoalpyca/README.md) | hardware | R2 | fake | `openai4s lab add labs/holtzmanjon__apoalpyca` |
| [Niryo pick-and-place planner (Unity Robotics Hub)](playground/robots/unity-technologies__unity-robotics-hub/README.md) | simulated | R0 | fake | `openai4s lab add robots/unity-technologies__unity-robotics-hub` |
| [Raspberry Pi hat IOC (caproto EPICS Channel Access)](playground/labs/danielballan__caproto-rpi/README.md) | hardware | R1 | fake | `openai4s lab add labs/danielballan__caproto-rpi` |
| [UR3 pick-and-place planner (Unity object pose estimation demo)](playground/robots/unity-technologies__robotics-object-pose-estimation/README.md) | simulated | R1 | fake | `openai4s lab add robots/unity-technologies__robotics-object-pose-estimation` |
