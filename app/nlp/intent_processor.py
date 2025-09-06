import re
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
import json

class IntentProcessor:
    def __init__(self):
        # Define booking-related keywords
        self.booking_keywords = [
            "book", "reserve", "schedule", "appointment", "session"
        ]
        
        self.games = {
            "counter-strike": ["cs", "counter strike", "counter-strike", "csgo"],
            "valorant": ["valorant", "val"],
            "fifa": ["fifa", "football"],
            "league of legends": ["lol", "league", "league of legends"],
            "dota 2": ["dota", "dota 2", "dota2"],
            "fortnite": ["fortnite", "fort"]
        }
        
        self.time_patterns = {
            r'\b(\d{1,2})\s*(?:am|pm)\b': self._parse_12_hour,
            r'\b(\d{1,2}):(\d{2})\s*(?:am|pm)?\b': self._parse_time_with_minutes,
            r'\btomorrow\b': self._parse_tomorrow,
            r'\btoday\b': self._parse_today,
            r'\bnext\s+(\w+)\b': self._parse_next_day
        }
    
    def process_voice_input(self, text: str) -> Dict[str, Any]:
        """
        Process voice input and extract booking intent and entities
        """
        text = text.lower().strip()
        
        result = {
            "intent": self._detect_intent(text),
            "entities": self._extract_entities(text),
            "confidence": 0.8,  # Simplified confidence score
            "original_text": text
        }
        
        return result
    
    def _detect_intent(self, text: str) -> str:
        """
        Detect the user's intent from the text
        """
        if any(keyword in text for keyword in self.booking_keywords):
            if "cancel" in text or "delete" in text:
                return "cancel_booking"
            elif "change" in text or "reschedule" in text or "modify" in text:
                return "modify_booking"
            else:
                return "create_booking"
        
        elif "available" in text or "check" in text:
            return "check_availability"
        
        elif "status" in text or "confirm" in text:
            return "check_booking_status"
        
        else:
            return "unknown"
    
    def _extract_entities(self, text: str) -> Dict[str, Any]:
        """
        Extract entities like game, time, date from text
        """
        entities = {}
        
        # Extract game type
        game = self._extract_game(text)
        if game:
            entities["game_type"] = game
        
        # Extract time/date
        time_info = self._extract_time(text)
        if time_info:
            entities.update(time_info)
        
        # Extract duration
        duration = self._extract_duration(text)
        if duration:
            entities["duration"] = duration
        
        # Extract player info (phone, name)
        contact = self._extract_contact_info(text)
        if contact:
            entities.update(contact)
        
        return entities
    
    def _extract_game(self, text: str) -> Optional[str]:
        """
        Extract game type from text
        """
        for game, aliases in self.games.items():
            for alias in aliases:
                if alias in text:
                    return game
        return None
    
    def _extract_time(self, text: str) -> Dict[str, Any]:
        """
        Extract time and date information
        """
        time_info = {}
        
        for pattern, parser in self.time_patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                parsed_time = parser(match)
                if parsed_time:
                    time_info.update(parsed_time)
                    break
        
        return time_info
    
    def _extract_duration(self, text: str) -> Optional[int]:
        """
        Extract session duration in hours
        """
        # Look for patterns like "2 hours", "1 hour", "for 3 hours"
        duration_pattern = r'(?:for\s+)?(\d+)\s*hours?'
        match = re.search(duration_pattern, text, re.IGNORECASE)
        
        if match:
            return int(match.group(1))
        
        # Default duration if not specified
        return 2
    
    def _extract_contact_info(self, text: str) -> Dict[str, str]:
        """
        Extract phone number or name if mentioned
        """
        contact = {}
        
        # Extract phone number (simplified pattern)
        phone_pattern = r'\b(\d{10,11})\b'
        phone_match = re.search(phone_pattern, text)
        if phone_match:
            contact["phone"] = phone_match.group(1)
        
        # Extract name patterns like "my name is John" or "I'm Jane"
        name_patterns = [
            r'(?:my name is|i\'?m|call me)\s+([a-zA-Z]+)',
            r'this is\s+([a-zA-Z]+)'
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                contact["name"] = match.group(1).title()
                break
        
        return contact
    
    # Time parsing helper methods
    def _parse_12_hour(self, match) -> Dict[str, datetime]:
        hour = int(match.group(1))
        # Assume PM for hours 1-11, AM for 12
        if hour != 12:
            hour += 12  # Convert to PM
        
        today = datetime.now().replace(hour=hour, minute=0, second=0, microsecond=0)
        return {"booking_time": today}
    
    def _parse_time_with_minutes(self, match) -> Dict[str, datetime]:
        hour = int(match.group(1))
        minute = int(match.group(2))
        
        today = datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
        return {"booking_time": today}
    
    def _parse_tomorrow(self, match) -> Dict[str, datetime]:
        tomorrow = datetime.now() + timedelta(days=1)
        return {"booking_date": tomorrow.date()}
    
    def _parse_today(self, match) -> Dict[str, datetime]:
        today = datetime.now()
        return {"booking_date": today.date()}
    
    def _parse_next_day(self, match) -> Dict[str, datetime]:
        # Simplified - just add a day for now
        next_day = datetime.now() + timedelta(days=1)
        return {"booking_date": next_day.date()}