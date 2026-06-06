import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';

import 'flet_pose_camera_view.dart';

Widget? createControl(Key? key, Control control) {
  switch (control.type) {
    case "pose_camera_view":
      return PoseCameraViewControl(key: key, control: control);
    default:
      return null;
  }
}
