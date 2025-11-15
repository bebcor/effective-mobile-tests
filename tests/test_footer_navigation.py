import pytest
import allure
from playwright.sync_api import expect


@allure.epic("Главная страница effective-mobile.ru")
@allure.feature("Навигация по футеру")
class TestFooterNavigation:
    
    @allure.story("Навигация по разделу 'Компания'")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("link_method,expected_url", [
        ("click_about", "https://www.effective-mobile.ru/#about"),
        ("click_vacancies", "https://www.effective-mobile.ru/#specializations"),
        ("click_reviews", "https://www.effective-mobile.ru/#testimonials"),
        ("click_contacts", "https://www.effective-mobile.ru/#contact"),
    ])
    @pytest.mark.ui
    @pytest.mark.navigation
    def test_company_links_navigation(self, main_page, link_method, expected_url):
        main_page.navigate()
        method = getattr(main_page, link_method)
        method()
        expect(main_page.page).to_have_url(expected_url)
        main_page.take_screenshot(f"after_{link_method}")
    
    @allure.story("Навигация по разделу 'Услуги'")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("link_method,expected_url", [
        ("click_outstaff", "https://www.effective-mobile.ru/#services"),
        ("click_employment", "https://www.effective-mobile.ru/#services"),
        ("click_consultation", "https://www.effective-mobile.ru/#contact"),
    ])
    @pytest.mark.ui
    @pytest.mark.navigation
    def test_services_links_navigation(self, main_page, link_method, expected_url):
        main_page.navigate()
        method = getattr(main_page, link_method)
        method()
        expect(main_page.page).to_have_url(expected_url)
        main_page.take_screenshot(f"after_{link_method}")
    
    @allure.story("Проверка наличия локаторов")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_footer_links_presence(self, main_page):
        main_page.navigate()
        
        links_to_check = [
            main_page.about_link,
            main_page.vacancies_link,
            main_page.reviews_link,
            main_page.contacts_link,
            main_page.outstaff_link,
            main_page.employment_link,
            main_page.consultation_link,
        ]
        
        for i, link in enumerate(links_to_check, 1):
            with allure.step(f"Проверка наличия ссылки {i}"):
                link.wait_for(state="visible", timeout=10000)
                assert link.is_visible(), f"Ссылка {i} не найдена на странице"
        
        main_page.take_screenshot("all_footer_links_present")