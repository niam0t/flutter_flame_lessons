import '../brick_breaker.dart';
import '../configs.dart';

import 'package:flame/components.dart';
import 'package:material_ui/material_ui.dart';

class GameWorld()
    extends RectangleComponent
    with HasGameReference<BrickBreaker> {
  this
    : super(
        paint: Paint()
          ..color = Colors.white
          ..style = PaintingStyle.stroke
          ..strokeWidth = 4,
        anchor: .topLeft,
        size: Vector2(Configs.width, Configs.height),
      );
}
