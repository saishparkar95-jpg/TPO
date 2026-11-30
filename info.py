class course_info:

    collegeName = "Saraswati College of Engineering"

    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    def get_name(self):
        return self.name

    def get_duration(self):
        return self.duration


c1 = course_info("Python", "3 months")

print("College Name:", course_info.collegeName)
print("Course Name:", c1.get_name())
print("Course Duration:", c1.get_duration())
