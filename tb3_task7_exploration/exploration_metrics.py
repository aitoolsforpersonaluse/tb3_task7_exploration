import csv
import os
from datetime import datetime
import numpy as np
import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid


class ExplorationMetrics(Node):
    def __init__(self):
        super().__init__('exploration_metrics')
        self.declare_parameter('run_name', 'world1')
        self.declare_parameter('output_dir', '')

        run_name = self.get_parameter('run_name').get_parameter_value().string_value
        output_dir = self.get_parameter('output_dir').get_parameter_value().string_value

        if not output_dir:
            output_dir = os.path.expanduser(
                '~/turtlebot3_ws/src/tb3_task7_exploration/metrics'
            )
        os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        self.csv_path = os.path.join(output_dir, f'{run_name}_{timestamp}.csv')

        self.start_time = None
        self.csv_file = open(self.csv_path, 'w', newline='')
        self.writer = csv.writer(self.csv_file)
        self.writer.writerow([
            'elapsed_s',
            'resolution_m',
            'width',
            'height',
            'known_cells',
            'free_cells',
            'occupied_cells',
            'unknown_cells',
            'explored_area_m2',
        ])

        self.sub = self.create_subscription(OccupancyGrid, '/map', self.map_cb, 10)
        self.get_logger().info(f'Logging metrics to: {self.csv_path}')

    def map_cb(self, msg: OccupancyGrid):
        now = self.get_clock().now()
        if self.start_time is None:
            self.start_time = now
            self.get_logger().info('First /map received — exploration timer started.')

        data = np.asarray(msg.data, dtype=np.int16)
        unknown_cells = int(np.count_nonzero(data == -1))
        free_cells = int(np.count_nonzero(data == 0))
        occupied_cells = int(np.count_nonzero(data > 0))
        known_cells = free_cells + occupied_cells

        res = float(msg.info.resolution)
        explored_area_m2 = known_cells * (res ** 2)
        elapsed_s = (now - self.start_time).nanoseconds / 1e9

        self.writer.writerow([
            f'{elapsed_s:.2f}',
            res,
            msg.info.width,
            msg.info.height,
            known_cells,
            free_cells,
            occupied_cells,
            unknown_cells,
            f'{explored_area_m2:.3f}',
        ])
        self.csv_file.flush()

        self.get_logger().info(
            f't={elapsed_s:6.1f}s | known={known_cells:7d} cells | area={explored_area_m2:6.2f} m^2'
        )

    def destroy_node(self):
        if hasattr(self, 'csv_file') and not self.csv_file.closed:
            self.csv_file.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = ExplorationMetrics()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()