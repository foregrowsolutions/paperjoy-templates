"""
Festivals and special days, and when their templates show in the app.

A template with an occasion appears in the app's lists from `before` days ahead until `after` days after
the date. Outside that window it is hidden from the lists but can still be found by searching
(for example "Diwali").

  every: "MM-DD"  -> the same date every year (Christmas, Republic Day …)
  dates: [...]    -> festivals that follow the lunar calendar move every year: list each year's date.

Lunar dates come from published 2027/2028 Hindu and Islamic calendars. Eid dates depend on the moon
sighting and can move by a day. Add next year's dates here every year and run build.py; the app picks
them up without an app update.
"""

OCCASIONS = [
    dict(id="new-year", name="New Year", emoji="🎆", every="01-01", before=15, after=1),
    dict(id="lohri", name="Lohri", emoji="🔥", every="01-13", before=15, after=0),
    dict(id="sankranti", name="Makar Sankranti & Pongal", emoji="🪁", dates=["2027-01-15"], before=15, after=1),
    dict(id="republic-day", name="Republic Day", emoji="🇮🇳", every="01-26", before=15, after=0),
    dict(id="valentine", name="Valentine's Day", emoji="❤️", every="02-14", before=15, after=0),
    dict(id="maha-shivratri", name="Maha Shivratri", emoji="🔱", dates=["2027-03-06"], before=15, after=0),
    dict(id="womens-day", name="Women's Day", emoji="💐", every="03-08", before=15, after=0),
    dict(id="eid-al-fitr", name="Eid al-Fitr", emoji="🌙", dates=["2027-03-10", "2028-02-26"], before=30, after=2),
    dict(id="holi", name="Holi", emoji="🎨", dates=["2027-03-22", "2028-03-11"], before=30, after=1),
    dict(id="ugadi", name="Gudi Padwa & Ugadi", emoji="🌼", dates=["2027-04-07"], before=15, after=0),
    dict(id="mothers-day", name="Mother's Day", emoji="🌷", dates=["2027-05-09", "2028-05-14"], before=15, after=0),
    dict(id="eid-al-adha", name="Eid al-Adha", emoji="🕌", dates=["2027-05-17"], before=30, after=2),
    dict(id="fathers-day", name="Father's Day", emoji="👔", dates=["2027-06-20", "2028-06-18"], before=15, after=0),
    dict(id="independence-day", name="Independence Day", emoji="🇮🇳", every="08-15", before=15, after=0),
    dict(id="raksha-bandhan", name="Raksha Bandhan", emoji="🧵", dates=["2027-08-17", "2028-08-05"], before=30, after=1),
    dict(id="janmashtami", name="Janmashtami", emoji="🦚", dates=["2027-08-25"], before=15, after=0),
    dict(id="ganesh-chaturthi", name="Ganesh Chaturthi", emoji="🐘", dates=["2027-09-04", "2028-08-23"], before=30, after=10),
    dict(id="teachers-day", name="Teachers' Day", emoji="📚", every="09-05", before=15, after=0),
    dict(id="onam", name="Onam", emoji="🌸", dates=["2027-09-12"], before=15, after=0),
    dict(id="navratri", name="Navratri", emoji="💃", dates=["2027-09-30"], before=30, after=9),
    dict(id="dussehra", name="Dussehra", emoji="🏹", dates=["2027-10-09", "2028-09-27"], before=15, after=0),
    dict(id="karwa-chauth", name="Karwa Chauth", emoji="🌕", dates=["2027-10-18"], before=15, after=0),
    dict(id="diwali", name="Diwali", emoji="🪔", dates=["2027-10-29", "2028-10-17"], before=30, after=2),
    dict(id="bhai-dooj", name="Bhai Dooj", emoji="🍬", dates=["2027-10-31"], before=15, after=0),
    dict(id="chhath", name="Chhath Puja", emoji="🌅", dates=["2027-11-04"], before=15, after=1),
    dict(id="childrens-day", name="Children's Day", emoji="🧒", every="11-14", before=15, after=0),
    dict(id="christmas", name="Christmas", emoji="🎄", every="12-25", before=30, after=1),
]
