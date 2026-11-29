class TimeMap:

    def __init__(self):
        self.keys = defaultdict(dict)
        #{alice:{timestamp:value, }

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keys[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        tslist = list(self.keys[key])
        if timestamp in tslist: 
            return self.keys[key][timestamp]
        else:
            tslist.append(timestamp)
            tslist = sorted(tslist)
            tsPos = tslist.index(timestamp)
            if tsPos == 0:
                return ""
            useTs = tslist[tsPos - 1]
            return self.keys[key][useTs]
        

