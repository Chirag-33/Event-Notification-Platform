from collections import defaultdict
from typing import Callable, Dict, List
from app.models.event import EventDB

class EventDispatcher:
    def __init__(self):
        self.__handlers:Dict[str,List[Callable]] = defaultdict(list)

    def register(self, event_name:str , handler:Callable):
        self.__handlers[event_name].append(handler)
    
    def dispatch(self,event:EventDB):
        handlers = self.__handlers.get(event.name,[])
        for handler in handlers:
            handler(event)
            
dispatcher = EventDispatcher()
