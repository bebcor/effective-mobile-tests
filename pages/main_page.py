from playwright.sync_api import Page
from .base_page import BasePage
import allure


class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        
        self.about_link = page.locator("footer a[href*='#about']:has-text('О нас')").first
        self.vacancies_link = page.locator("footer a[href*='#specializations']:has-text('Вакансии')").first
        self.reviews_link = page.locator("footer a[href*='#testimonials']:has-text('Отзывы')").first
        self.contacts_link = page.locator("footer").locator("a[href*='#contact']:has-text('Контакты')").first
        
        self.outstaff_link = page.locator("footer a[href*='#services']:has-text('Аутстафф')").first
        self.employment_link = page.locator("footer a[href*='#services']:has-text('Трудоустройство')").first
        self.consultation_link = page.locator("footer").locator("a[href*='#contact']:has-text('Консультация')").first
        
        self.leave_request_button = page.locator("button:has-text('Оставить заявку'), a:has-text('Оставить заявку'), [class*='request'], [class*='application']").first
        self.learn_more_button = page.locator("button:has-text('Узнать больше'), a:has-text('Узнать больше'), [class*='learn'], [class*='more']").first
        self.actual_vacancies_link = page.locator("a[href*='ai-hunt.ru/vacancies'], a:has-text('Актуальные вакансии'), a[href*='vacancies']").first
    @allure.step("Кликнуть на 'О нас' в футере")
    def click_about(self) -> None:
        self.about_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.about_link.click()
        self.page.wait_for_timeout(1000)
        about_element = self.page.locator("#about, [id*='about']").first
        element_count = about_element.count()
        if element_count == 0:
            allure.attach(
                self.page.screenshot(),
                name="about_element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #about не найден на странице после клика на 'О нас'. URL изменился, но блок отсутствует - это баг на сайте.")
        
        if not about_element.is_visible():
            allure.attach(
                self.page.screenshot(),
                name="about_element_not_visible",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #about найден, но не виден после клика на 'О нас'")
    
    @allure.step("Кликнуть на 'Вакансии' в футере")
    def click_vacancies(self) -> None:
        self.vacancies_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        initial_scroll = self.page.evaluate("window.pageYOffset")
        self.vacancies_link.click()
        self.page.wait_for_timeout(1500)
        final_scroll = self.page.evaluate("window.pageYOffset")
        
        scroll_happened = abs(final_scroll - initial_scroll) > 50
        if not scroll_happened:
            allure.attach(
                self.page.screenshot(),
                name="vacancies_no_scroll",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(
                f"Скролл к блоку #specializations не произошел после клика на 'Вакансии'. "
                f"Начальная позиция: {initial_scroll}, конечная позиция: {final_scroll}"
            )
        
        specializations_element = self.page.locator("#specializations, [id*='specializations']").first
        element_count = specializations_element.count()
        if element_count == 0:
            allure.attach(
                self.page.screenshot(),
                name="specializations_element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(
                "Элемент #specializations не найден на странице после клика на 'Вакансии'. "
                "URL изменился, но блок отсутствует - это баг на сайте."
            )
        
        try:
            element_rect = specializations_element.bounding_box()
            if element_rect is None:
                raise AssertionError("Элемент #specializations найден, но не имеет координат")
            
            viewport_height = self.page.viewport_size['height']
            if element_rect['y'] > viewport_height + 500:
                allure.attach(
                    self.page.screenshot(),
                    name="specializations_too_far",
                    attachment_type=allure.attachment_type.PNG
                )
                raise AssertionError(
                    f"Элемент #specializations слишком далеко от viewport. "
                    f"Позиция элемента: y={element_rect['y']}, высота viewport: {viewport_height}. "
                    f"Скролл произошел, но элемент не попал в видимую область."
                )
        except AssertionError:
            raise
        except Exception as e:
            allure.attach(
                self.page.screenshot(),
                name="specializations_check_error",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError(f"Ошибка при проверке элемента #specializations: {str(e)}")
    
    @allure.step("Кликнуть на 'Отзывы' в футере")
    def click_reviews(self) -> None:
        self.reviews_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.reviews_link.click()
        self.page.wait_for_timeout(1000)
        testimonials_element = self.page.locator("#testimonials, [id*='testimonials']").first
        element_count = testimonials_element.count()
        if element_count == 0:
            allure.attach(
                self.page.screenshot(),
                name="testimonials_element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #testimonials не найден на странице после клика на 'Отзывы'. URL изменился, но блок отсутствует - это баг на сайте.")
        
        if not testimonials_element.is_visible():
            allure.attach(
                self.page.screenshot(),
                name="testimonials_element_not_visible",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #testimonials найден, но не виден после клика на 'Отзывы'")
    
    @allure.step("Кликнуть на 'Контакты' в футере")
    def click_contacts(self) -> None:
        self.contacts_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.contacts_link.click()
        self.page.wait_for_timeout(1000)
        contact_element = self.page.locator("#contact, [id*='contact']").first
        try:
            contact_element.wait_for(state="visible", timeout=3000)
        except Exception:
            allure.attach(
                self.page.screenshot(),
                name="contact_element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #contact не найден или не виден после клика на 'Контакты'")
    
    @allure.step("Кликнуть на 'Аутстафф' в футере")
    def click_outstaff(self) -> None:
        self.outstaff_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.outstaff_link.click()
        self.page.wait_for_timeout(1000)
        services_element = self.page.locator("#services, [id*='services']").first
        try:
            services_element.wait_for(state="visible", timeout=3000)
        except Exception:
            allure.attach(
                self.page.screenshot(),
                name="services_element_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #services не найден или не виден после клика на 'Аутстафф'")
    
    @allure.step("Кликнуть на 'Трудоустройство' в футере")
    def click_employment(self) -> None:
        self.employment_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.employment_link.click()
        self.page.wait_for_timeout(1000)
        services_element = self.page.locator("#services, [id*='services']").first
        try:
            services_element.wait_for(state="visible", timeout=3000)
        except Exception:
            allure.attach(
                self.page.screenshot(),
                name="services_element_not_found_employment",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #services не найден или не виден после клика на 'Трудоустройство'")
    
    @allure.step("Кликнуть на 'Консультация' в футере")
    def click_consultation(self) -> None:
        self.consultation_link.wait_for(state="visible", timeout=10000)
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        self.consultation_link.click()
        self.page.wait_for_timeout(1000)
        contact_element = self.page.locator("#contact, [id*='contact']").first
        try:
            contact_element.wait_for(state="visible", timeout=3000)
        except Exception:
            allure.attach(
                self.page.screenshot(),
                name="contact_element_not_found_consultation",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Элемент #contact не найден или не виден после клика на 'Консультация'")
    @allure.step("Кликнуть на 'Оставить заявку' в футере")
    def click_leave_request(self) -> None:
        if not self.leave_request_button.count():
            allure.attach(
                self.page.screenshot(),
                name="leave_request_button_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Кнопка 'Оставить заявку' не найдена на странице. Проверьте локатор.")
        
        self.leave_request_button.wait_for(state="visible", timeout=5000)
        initial_url = self.page.url
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        initial_scroll = self.page.evaluate("window.pageYOffset")
        self.leave_request_button.click()
        self.page.wait_for_timeout(1500)
        assert self.page.url == initial_url, "URL не должен изменяться при клике на 'Оставить заявку'"
        final_scroll = self.page.evaluate("window.pageYOffset")
        assert abs(final_scroll - initial_scroll) > 50, "Должен произойти скролл страницы"
    
    @allure.step("Кликнуть на 'Узнать больше' в футере")
    def click_learn_more(self) -> None:
        if not self.learn_more_button.count():
            allure.attach(
                self.page.screenshot(),
                name="learn_more_button_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Кнопка 'Узнать больше' не найдена на странице. Проверьте локатор.")
        
        self.learn_more_button.wait_for(state="visible", timeout=5000)
        initial_url = self.page.url
        self.page.evaluate("window.scrollTo(0, 0)")
        self.page.wait_for_timeout(500)
        initial_scroll = self.page.evaluate("window.pageYOffset")
        self.learn_more_button.click()
        self.page.wait_for_timeout(1500)
        assert self.page.url == initial_url, "URL не должен изменяться при клике на 'Узнать больше'"
        final_scroll = self.page.evaluate("window.pageYOffset")
        assert abs(final_scroll - initial_scroll) > 50, "Должен произойти скролл страницы"
    
    @allure.step("Кликнуть на 'Актуальные вакансии' в футере")
    def click_actual_vacancies(self):
        if not self.actual_vacancies_link.count():
            allure.attach(
                self.page.screenshot(),
                name="actual_vacancies_link_not_found",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError("Ссылка 'Актуальные вакансии' не найдена на странице. Проверьте локатор.")
        
        self.actual_vacancies_link.wait_for(state="visible", timeout=5000)
        original_url = self.page.url
        context = self.page.context
        
        with context.expect_page(timeout=10000) as new_page_info:
            self.actual_vacancies_link.click()
        
        new_page = new_page_info.value
        new_page.wait_for_load_state("domcontentloaded", timeout=15000)
        
        return {
            "new_page": new_page,
            "original_url": original_url,
            "original_page": self.page
        }