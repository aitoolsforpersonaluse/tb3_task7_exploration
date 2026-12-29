# tb3_task7_exploration

Task 7 package for ROS 2 Jazzy autonomous exploration using `explore_lite`, `slam_toolbox`, and Nav2 on TurtleBot3.

## Package Layout
- `config/explore_params.yaml` — `explore_lite` frontier parameters
- `config/nav2_params.yaml` — Nav2 params with `TwistStamped` enabled for Jazzy `ros_gz_bridge`
- `launch/explore.launch.py` — launches `explore_node` with `use_sim_time`
- `tb3_task7_exploration/exploration_metrics.py` — logs `/map` area and elapsed time to CSV
- `maps/` — saved `world1_map` and `world2_map` (`.pgm`/`.yaml`)
- `metrics/` — CSV logs per run
- `docs/one_page_note.md` — Task 7 summary note

## Quick Run (ROS 2 Jazzy)
1. Build & source `~/ros2_ws` (`colcon build --symlink-install --packages-up-to explore_lite tb3_task7_exploration`).
2. Launch Gazebo (`turtlebot3_world.launch.py` or `turtlebot3_house.launch.py`), `slam_toolbox` (`online_async_launch.py`), Nav2 (`navigation_launch.py`), RViz2, `exploration_metrics`, and `explore.launch.py`.
3. Save maps with `nav2_map_server map_saver_cli`.
