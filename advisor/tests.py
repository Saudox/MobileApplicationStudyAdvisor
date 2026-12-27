from django.test import SimpleTestCase, override_settings


class CoursePlannerTests(SimpleTestCase):
    def test_course_eligibility_is_per_request(self):
        def eligible(completed):
            response = self.client.post(
                "/api/advisor/eligible/", {"completed": completed},
                content_type="application/json",
            )
            self.assertEqual(response.status_code, 200)
            return {course["code"] for course in response.json()["eligible_courses"]}

        courses = eligible(["math1"])
        self.assertIn("linear_algebra", courses)
        self.assertNotIn("math1", courses)
        self.assertNotIn("linear_algebra", eligible([]))

    def test_documentation_loads(self):
        self.assertEqual(self.client.get("/api/docs/").status_code, 200)

    @override_settings(GROQ_API_KEY="")
    def test_chat_without_key(self):
        response = self.client.post(
            "/api/advisor/ai-chat/", {"message": "Which courses can I take?"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 503)
