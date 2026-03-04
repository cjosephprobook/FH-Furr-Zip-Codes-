import pandas as pd


df = pd.read_excel('/Users/charlesjoseph/Downloads/ZIP Code quick check 2-23-2026.xlsx')


def get_zips(location):
    location_upper = location.strip().upper()
    services = ['HVAC Service', 'Electrcal Service', 'Plumbing Service', 'Drain Service']

    for service in services:
        mask = df[service].dropna().apply(
            lambda val: location_upper in [part.strip() for part in str(val).upper().split('/')]
        )
        zips = df.loc[mask, 'ZIP Code'].tolist()
        print(f"{location} - {service}: {len(zips)} zip codes")
        print(zips)
        print()


locations = [
    'ASHBURN',
    'FINKSBURG',
    'FREDERICKSBURG',
    'SOUTH BALTIMORE',
    'ALEXANDRIA',
    'MANASSAS',
    'ROCKVILLE',
    'ANNAPOLIS',
]

output = get_zips('ANNAPOLIS')
print(output)



# for loc in locations:
#     get_zips(loc)
#     print('---')
