import 'package:flet/flet.dart';
import 'package:flutter/material.dart';
import 'package:pose_camera_view/pose_camera_view.dart' as pcv;

class PoseCameraViewControl extends StatelessWidget {
  final Control control;

  const PoseCameraViewControl({
    super.key,
    required this.control,
  });

  @override
  Widget build(BuildContext context) {
    final elbowAngleMin = control.getDouble("elbow_angle_min", 60.0)!;
    final elbowAngleMax = control.getDouble("elbow_angle_max", 160.0)!;

    Widget myControl = pcv.PoseCameraView(
      elbowAngleMin: elbowAngleMin,
      elbowAngleMax: elbowAngleMax,
      onPoseData: (poseData) {
        control.triggerEvent(
          "pose_data",
          {
            "push_up_state": poseData.pushUpState.name,
          },
        );
      },
    );

    return LayoutControl(control: control, child: myControl);
  }
}
