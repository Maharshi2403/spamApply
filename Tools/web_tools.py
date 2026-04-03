# Web function : load_page, nevigator -> action_buttons, field_detection, click_element, take_snapshot

# Workflow:     load_page(): wait for ceratain time to load page
#                   if page loaded then navigator activate
#                       navigator has two powers 1) rout to next page (click next, submit, Apply), 2) fill info
#
#
#
#

import json
from playwright.sync_api import sync_playwright


ats_platforms = [
            "Workday",
            "Greenhouse",
            "Lever",
            "iCIMS",
            "Taleo",
            "SAP SuccessFactors",
            "BambooHR",
            "Rippling",
            "Workable",
            "SmartRecruiters",
            "JazzHR",
            "Bullhorn",
            "CEIPAL",
            "Indeed",
            "LinkedIn Jobs",
            "Glassdoor",
            "Monster",
            "ZipRecruiter",
            "SimplyHired",
            "Job Bank",
            "Workopolis",
            "Eluta",
            "TalentEgg",
            "Charity Village",
            "Collage HR",
            "Rise",
            "Folks ATS",
            "Dice",
            "Mediabistro",
            "Idealist",
            "Wellfound",
            "Hired",
        ]

class Webtools:

    
    def __init__(self, url: str):
         self.url  = url
         self.webinit()
         print("Page loaded!!")
         

    def webinit(self):
        with sync_playwright() as p:
            # Use channel="chrome" to launch the installed Google Chrome browser
            self.browser = p.chromium.launch(channel="chrome", headless=False)
            self.page = self.browser.new_page()
            self.page.goto(self.url)

    def webclose(self):
        self.browser.close()

    def ats_detection(self, components: list):
        print("ats load")
    

    def url_detection(self):
        
        for platform in ats_platforms:
            if(self.url.__contains__(platform)):
                self.selected_platform = platform


# detecting elements and catagorize them 
    def field_detection(self):
        
        fields = []

        input_handles = self.page.query_selector_all(
            "input:not([type=hidden]):not([type=submit]):not([type=button]):not([type=reset])"
         )
        for el in input_handles:
            field = self._describe_input(el)
            if field:
                fields.append(field)

        for el in self.page.query_selector_all("textarea"):
            label = self._find_label_for(el)
            fields.append({
                "type": "textarea",
                "label": label,
                "name": el.get_attribute("name") or el.get_attribute("id"),
                "placeholder": el.get_attribute("placeholder"),
                "required": el.get_attribute("required") is not None,
                "value": el.input_value() if self._is_visible(el) else None,
                "options": [],
            })

        for el in self.page.query_selector_all("select"):
            label = self._find_label_for(el)
            options = [opt.inner_text().strip() for opt in el.query_selector_all("option")]
            fields.append({
                "type": "select",
                "label": label,
                "name": el.get_attribute("name") or el.get_attribute("id"),
                "placeholder": None,
                "required": el.get_attribute("required") is not None,
                "value": el.input_value() if self._is_visible(el) else None,
                "options": options,
            })
        
        print(f"[WebBot] find_form_fields found {len(fields)} fields")
        for el in fields:
            print(el)

        for el in fields:
            with open ("fields.json", "w") as f:
                json.dump(el, f)

        print("file updated!")
        return fields




  


            
            