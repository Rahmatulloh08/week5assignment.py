from abc import ABC, abstractmethod
class Filter(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def apply(self, value):
        pass
    def check(self, value):
        result = self.apply(value)
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result
class ExtensionFilter(Filter):
    def __init__(self, allowed):
        self.allowed = allowed
        result = "Extension(" + ",".join(allowed) + ")"
        super().__init__(result)
    def apply(self, value):
        result = any(value.endswith("." + ext) for ext in self.allowed)
        return result
class MaxSizeFilter(Filter):
    def __init__(self, max_size):
        self.max_size = max_size
        result = f"MaxSize({max_size})"
        super().__init__(result)
    def apply(self, value):
        result = len(value) <= self.max_size
        return result
class NoSpacesFilter(Filter):
    def __init__(self):
        super().__init__("NoSpaces")
    def apply(self, value):
        result = " " not in value
        return result
class StartsWithLetterFilter:
    def __init__(self):
        self.name = "StartsWithLetter"
    def apply(self, value):
        result = bool(value) and value[0].isalpha()
        return result
    def check(self, value):
        result = self.apply(value)
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return result
class UploadReport:
    def __init__(self):
        self.entries = []
    def add(self, filter_name, value, passed):
        result = self.entries.append((filter_name, value, passed))
        return True
    def summary(self):
        total = len(self.entries)
        passed = sum(1 for _, _, p in self.entries if p)
        failed = total - passed
        result = (total, passed, failed)
        print(f"Total: {total}, Passed: {passed}, Failed: {failed}")
        return result
class UploadField:
    def __init__(self, field_name):
        self.field_name = field_name
        self.filters = []
        self.report = UploadReport()
    def add_filter(self, filter_obj):
        result = self.filters.append(filter_obj)
        return True
    def validate(self, value):
        print(f'Validating {self.field_name}: "{value}"')
        all_passed = True
        for f in self.filters:
            passed = f.check(value)
            self.report.add(f.name, value, passed)
            if not passed:
                all_passed = False
        result = all_passed
        return result
    def show_report(self):
        print(f"--- Report for {self.field_name} ---")
        result = self.report.summary()
        return result

upload = UploadField('avatar')
upload.add_filter(ExtensionFilter(['jpg', 'png', 'pdf']))
upload.add_filter(MaxSizeFilter(20))
upload.add_filter(NoSpacesFilter())
upload.add_filter(StartsWithLetterFilter())

valid1 = upload.validate('profile_pic.jpg')
print(f'Valid: {valid1}')
print()

valid2 = upload.validate('my document.exe')
print(f'Valid: {valid2}')
print()

valid3 = upload.validate('123.png')
print(f'Valid: {valid3}')
print()

upload.show_report()

try:
    f = Filter('test')
except TypeError:
    print('Cannot instantiate abstract class')