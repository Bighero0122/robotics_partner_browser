import json
import os
from kivy.event import EventDispatcher
from kivy.properties import ListProperty, ObjectProperty

class DataManager(EventDispatcher):
    partners = ListProperty([])
    selected_partner = ObjectProperty(None, allownone=True)
    
    def __init__(self):
        super().__init__()
        self.load_partners()
    
    def load_partners(self):
        try:
            data_path = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'partners.json')
            with open(data_path, 'r') as f:
                self.partners = json.load(f)
        except FileNotFoundError:
            self.partners = []
    
    def get_partner_by_id(self, partner_id):
        for partner in self.partners:
            if partner['id'] == partner_id:
                return partner
        return None
    
    def filter_partners(self, search_text="", selected_tags=None, sort_by="name"):
        if selected_tags is None:
            selected_tags = []
        
        filtered = self.partners[:]
        
        # Apply search filter
        if search_text:
            search_lower = search_text.lower()
            filtered = [p for p in filtered if 
                       search_lower in p['name'].lower() or 
                       search_lower in p['robot'].lower()]
        
        # Apply tag filter
        if selected_tags:
            filtered = [p for p in filtered if 
                       any(tag in p['tags'] for tag in selected_tags)]
        
        # Apply sorting
        if sort_by == "rating":
            filtered.sort(key=lambda x: x['reliability'], reverse=True)
        elif sort_by == "price":
            filtered.sort(key=lambda x: x['hourly_usd'])
        else:  # name
            filtered.sort(key=lambda x: x['name'])
        
        return filtered
    
    def get_all_tags(self):
        tags = set()
        for partner in self.partners:
            tags.update(partner['tags'])
        return sorted(list(tags))