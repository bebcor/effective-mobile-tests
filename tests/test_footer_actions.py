import pytest
import allure
from playwright.sync_api import expect


@allure.epic("Главная страница effective-mobile.ru")
@allure.feature("Действия в футере")
class TestFooterActions:
    @allure.story("Кнопка 'Оставить заявку'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_leave_request_button_scroll(self, main_page):
        main_page.navigate()
        initial_url = main_page.page.url
        main_page.click_leave_request()
        expect(main_page.page).to_have_url(initial_url)
        main_page.take_screenshot("after_leave_request_click")
    
    @allure.story("Кнопка 'Узнать больше'")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_learn_more_button_scroll(self, main_page):
        main_page.navigate()
        initial_url = main_page.page.url
        main_page.click_learn_more()
        expect(main_page.page).to_have_url(initial_url)
        main_page.take_screenshot("after_learn_more_click")
    
    @allure.story("Ссылка 'Актуальные вакансии'")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    @pytest.mark.navigation
    def test_actual_vacancies_redirect(self, main_page):
        main_page.navigate()
        expected_original_url = "https://www.effective-mobile.ru"
        
        result = main_page.click_actual_vacancies()
        new_page = result["new_page"]
        original_url = result["original_url"]
        original_page = result["original_page"]
        
        with allure.step("Проверка новой вкладки"):
            new_page_url = new_page.url
            expected_new_url = "https://ai-hunt.ru/vacancies/"
            
            if not new_page_url.startswith("https://ai-hunt.ru/vacancies"):
                allure.attach(
                    new_page.screenshot(),
                    name="actual_vacancies_wrong_new_tab",
                    attachment_type=allure.attachment_type.PNG
                )
                new_page.close()
                raise AssertionError(
                    f"Новая вкладка открылась с неправильным URL. "
                    f"Ожидался: {expected_new_url}, получен: {new_page_url}"
                )
            
            expect(new_page).to_have_url("https://ai-hunt.ru/vacancies/", timeout=5000)
            allure.attach(
                new_page.screenshot(),
                name="actual_vacancies_new_tab",
                attachment_type=allure.attachment_type.PNG
            )
        
        with allure.step("Проверка старой вкладки"):
            original_page.wait_for_timeout(1000)
            current_original_url = original_page.url
            
            if current_original_url != original_url:
                allure.attach(
                    original_page.screenshot(),
                    name="actual_vacancies_old_tab_bug",
                    attachment_type=allure.attachment_type.PNG
                )
                new_page.close()
                raise AssertionError(
                    f"БАГ НА САЙТЕ: Старая вкладка изменила URL. "
                    f"Ожидался URL: {original_url}, "
                    f"получен: {current_original_url}. "
                    f"Это баг - при открытии новой вкладки старая не должна менять URL."
                )
            
            if not current_original_url.startswith(expected_original_url):
                allure.attach(
                    original_page.screenshot(),
                    name="actual_vacancies_old_tab_wrong_domain",
                    attachment_type=allure.attachment_type.PNG
                )
                new_page.close()
                raise AssertionError(
                    f"Старая вкладка изменила домен. "
                    f"Ожидался домен: {expected_original_url}, "
                    f"получен: {current_original_url}"
                )
            
            allure.attach(
                original_page.screenshot(),
                name="actual_vacancies_old_tab_ok",
                attachment_type=allure.attachment_type.PNG
            )
        
        new_page.close()
        main_page.take_screenshot("after_actual_vacancies_test")
    
    @allure.story("Проверка наличия кнопок действий")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_footer_action_buttons_presence(self, main_page):
        main_page.navigate()
        
        action_buttons = [
            ("Оставить заявку", main_page.leave_request_button),
            ("Узнать больше", main_page.learn_more_button),
            ("Актуальные вакансии", main_page.actual_vacancies_link),
        ]
        
        for button_name, button_locator in action_buttons:
            with allure.step(f"Проверка наличия кнопки '{button_name}'"):
                count = button_locator.count()
                if count == 0:
                    main_page.take_screenshot(f"{button_name}_not_found")
                    raise AssertionError(f"Кнопка '{button_name}' не найдена на странице (найдено элементов: {count}). Проверьте локатор.")
                button_locator.wait_for(state="visible", timeout=5000)
                assert button_locator.is_visible(), f"Кнопка '{button_name}' не видна на странице"
        
        main_page.take_screenshot("all_footer_action_buttons_present")

