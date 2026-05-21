import 'package:flutter/material.dart';
import 'core/utils/config.dart';

void main() {
  runApp(const DailyEaseApp());
}

class DailyEaseApp extends StatelessWidget {
  const DailyEaseApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Builder(
        builder: (context) {
          ResponsiveConfig.init(context);
          return const DemoResponsiveScreen();
        },
      ),
    );
  }
}

class DemoResponsiveScreen extends StatelessWidget {
  const DemoResponsiveScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF6F4F0),
      body: SafeArea(
        child: Padding(
          padding: EdgeInsets.symmetric(
            horizontal: ResponsiveConfig.w(20),
            vertical: ResponsiveConfig.h(16),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'Daily Ease',
                style: TextStyle(
                  fontSize: ResponsiveConfig.sp(28),
                  fontWeight: FontWeight.w700,
                ),
              ),
              SizedBox(height: ResponsiveConfig.h(12)),
              Text(
                'Responsive sizing check',
                style: TextStyle(
                  fontSize: ResponsiveConfig.sp(16),
                  color: Colors.black54,
                ),
              ),
              SizedBox(height: ResponsiveConfig.h(24)),
              Container(
                height: ResponsiveConfig.h(140),
                width: double.infinity,
                decoration: BoxDecoration(
                  color: const Color(0xFF2E5BFF),
                  borderRadius: BorderRadius.circular(
                    ResponsiveConfig.r(16),
                  ),
                ),
                child: Center(
                  child: Text(
                    'Card',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: ResponsiveConfig.sp(20),
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
              ),
              SizedBox(height: ResponsiveConfig.h(20)),
              Row(
                children: [
                  Expanded(
                    child: Container(
                      height: ResponsiveConfig.h(90),
                      decoration: BoxDecoration(
                        color: const Color(0xFFFFC857),
                        borderRadius: BorderRadius.circular(
                          ResponsiveConfig.r(12),
                        ),
                      ),
                    ),
                  ),
                  SizedBox(width: ResponsiveConfig.w(16)),
                  Expanded(
                    child: Container(
                      height: ResponsiveConfig.h(90),
                      decoration: BoxDecoration(
                        color: const Color(0xFF6BCB77),
                        borderRadius: BorderRadius.circular(
                          ResponsiveConfig.r(12),
                        ),
                      ),
                    ),
                  ),
                ],
              ),
              SizedBox(height: ResponsiveConfig.h(24)),
              ElevatedButton(
                onPressed: () {},
                style: ElevatedButton.styleFrom(
                  minimumSize: Size(
                    double.infinity,
                    ResponsiveConfig.h(52),
                  ),
                  textStyle: TextStyle(
                    fontSize: ResponsiveConfig.sp(16),
                    fontWeight: FontWeight.w600,
                  ),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(
                      ResponsiveConfig.r(12),
                    ),
                  ),
                ),
                child: const Text('Continue'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
