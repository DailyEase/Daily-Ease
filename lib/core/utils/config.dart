import 'dart:math' as math;
import 'package:flutter/widgets.dart';

class ResponsiveConfig {
  ResponsiveConfig._();

  static const Size _designSize = Size(375, 812);
  static double _scaleWidth = 1;
  static double _scaleHeight = 1;
  static double _scaleText = 1;

  static void init(BuildContext context, {Size designSize = _designSize}) {
    final size = MediaQuery.sizeOf(context);
    _scaleWidth = size.width / designSize.width;
    _scaleHeight = size.height / designSize.height;
    _scaleText = math.min(_scaleWidth, _scaleHeight);
  }

  static double w(double value) => value * _scaleWidth;
  static double h(double value) => value * _scaleHeight;
  static double sp(double value) => value * _scaleText;
  static double r(double value) => value * _scaleText;
}
