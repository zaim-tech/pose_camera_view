import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';

import 'create_control.dart';

class Extension extends FletExtension {
  @override
  Widget? createWidget(Key? key, Control control) {
    return createControl(key, control);
  }
}
