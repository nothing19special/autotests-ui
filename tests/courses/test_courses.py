import pytest
from pages.courses.courses_list_page import CoursesListPage
from pages.courses.create_course_page import CreateCoursePage
from pages.base_page import BasePage

@pytest.mark.courses
@pytest.mark.regression
class TestCourses:
    def test_empty_courses_list(self, courses_list_page: CoursesListPage):
        # Прямой переход на страницу "Courses"
        courses_list_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')

        courses_list_page.navbar.check_visible("nickname")
        courses_list_page.sidebar.check_visible()
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.check_visible_empty_view()

    def test_create_course(self, create_course_page: CreateCoursePage, courses_list_page: CoursesListPage):
        create_course_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses/create')
        # Проверка пустой страницы создания курса
        create_course_page.create_course_toolbar_view.check_visible()
        create_course_page.create_course_toolbar_view.check_visible()
        create_course_page.image_upload_widget.check_visible(is_image_uploaded=False)
        create_course_page.create_course_form.check_visible(
            title="",
            description="",
            estimated_time="",
            max_score="0",
            min_score="0"
        )
        create_course_page.create_course_exercises_toolbar_view.check_visible()
        create_course_page.check_visible_exercises_empty_view()
        # Заполнение страницы курса
        create_course_page.image_upload_widget.upload_preview_image('./testdata/files/15745135259_7d4dbff3bb_o.jpg')
        create_course_page.image_upload_widget.check_visible(is_image_uploaded=True)
        create_course_page.create_course_form.fill(
            title="Playwright",
            estimated_time="2 weeks",
            description="Playwright",
            max_score="100",
            min_score="10"
        )
        create_course_page.create_course_toolbar_view.click_create_course_button()
        # Проверка разводящей страницы после заполнения курса
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.course_view.check_visible(
            index=0, title="Playwright", max_score="100", min_score="10", estimated_time="2 weeks"
        )

    def test_edit_course(self, create_course_page: CreateCoursePage, courses_list_page: CoursesListPage):
        create_course_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses/create')
        create_course_page.image_upload_widget.upload_preview_image('./testdata/files/15745135259_7d4dbff3bb_o.jpg')
        create_course_page.create_course_form.fill(
            title="The best course ever",
            estimated_time="Eternity",
            description="Best course ever",
            max_score="1000",
            min_score="1"
        )
        create_course_page.create_course_toolbar_view.click_create_course_button()
        courses_list_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')
        courses_list_page.course_view.check_visible(index=0)
        courses_list_page.course_view.check_have_value(
            index=0,
            title="The best course ever",
            max_score="1000",
            min_score="1",
            estimated_time="Eternity"
        )
        courses_list_page.course_view_menu.click_edit(index=0)
        create_course_page.create_course_form.fill(
            title="The worst course ever",
            estimated_time="One day",
            description="Worst course ever",
            max_score="20",
            min_score="2"
        )
        create_course_page.create_course_toolbar_view.click_create_course_button()
        courses_list_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')
        courses_list_page.course_view.check_visible(index=0)
        courses_list_page.course_view.check_have_value(
            index=0,
            title="The worst course ever",
            max_score="20",
            min_score="2",
            estimated_time="One day"
        )


