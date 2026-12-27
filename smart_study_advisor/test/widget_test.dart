import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:smart_study_advisor/main.dart';

void main() {
  testWidgets('The app opens on the study dashboard', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const SmartStudyAdvisorApp());

    expect(find.text('Study Advisor'), findsOneWidget);
    expect(find.text('Dashboard'), findsOneWidget);
    expect(find.text('Courses'), findsOneWidget);
  });
}
