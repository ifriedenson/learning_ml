country_age2  = (
    (6.829, 77.1),  # Lithuania
    (6.792, 81.4),  # Slovenia
    (6.775, 79.8),  # Czechia
    (6.759, 82.9),  # United Arab Emirates
    (6.673, 78.6),  # Poland
    (6.669, 80.6),  # Taiwan
    (6.661, 78.1),  # Uruguay
    (6.659, 79.2),  # Kosovo
    (6.606, 76.2),  # Serbia
    (6.600, 78.7),  # Saudi Arabia
    (6.565, 83.1),  # Singapore
    (6.563, 76.3),  # Romania
    (6.492, 72.1),  # El Salvador
    (6.417, 79.2),  # Estonia
    (6.407, 79.6),  # Panama
    (6.378, 74.4),  # Kazakhstan
    (6.362, 72.6),  # Guatemala
    (6.361, 81.2),  # Chile
    (6.330, 74.8),  # Nicaragua
    (6.316, 83.5),  # Malta
    (6.221, 78.1),  # Slovakia
    (6.207, 75.9),  # Latvia
    (6.197, 80.0),  # Oman
    (6.193, 73.8),  # Uzbekistan
    (6.172, 74.0),  # Paraguay
    (6.136, 77.9),  # Bosnia and Herzegovina
    (6.030, 81.3),  # Bahrain
    (6.013, 82.5),  # Portugal
    (6.004, 77.7),  # Colombia
    (5.965, 77.5),  # Ecuador
    (5.964, 72.9),  # Honduras
    (5.955, 76.5),  # Malaysia
    (5.947, 77.4),  # Peru
    (5.945, 73.2),  # Russia
    (5.942, 81.8),  # Cyprus
    (5.915, 76.9),  # Hungary
    (5.905, 74.7),  # Trinidad and Tobago
    (5.877, 77.5),  # Montenegro
    (5.870, 78.5),  # Croatia
    (5.868, 68.6),  # Bolivia
)

countrystuff = (
    (7.741, 81.7),  # Finland
    (7.583, 81.8),  # Denmark
    (7.525, 82.7),  # Iceland
    (7.344, 83.3),  # Sweden
    (7.341, 82.5),  # Israel
    (7.319, 82.0),  # Netherlands
    (7.302, 83.1),  # Norway
    (7.122, 82.2),  # Luxembourg
    (7.060, 84.0),  # Switzerland
    (7.057, 83.1),  # Australia
    (7.029, 82.0),  # New Zealand
    (6.955, 80.8),  # Costa Rica
    (6.951, 79.7),  # Kuwait
    (6.905, 81.6),  # Austria
    (6.900, 81.3),  # Canada
    (6.894, 82.1),  # Belgium
    (6.838, 82.4),  # Ireland
    (6.725, 78.4),  # United States
    (6.719, 81.0),  # Germany
    (6.749, 81.3),  # United Kingdom
    (6.609, 82.6),  # France
    (6.421, 83.9),  # Spain
    (6.324, 83.7),  # Italy
    (6.060, 84.1),  # Japan
    (6.058, 83.4),  # South Korea
    (6.272, 75.8),  # Brazil
    (6.678, 75.1),  # Mexico
    (6.188, 77.4),  # Argentina
    (5.973, 78.0),  # China
    (6.127, 79.7),  # Thailand
    (6.043, 74.6),  # Vietnam
    (4.054, 67.7),  # India
    (3.977, 70.2),  # Egypt
    (4.395, 62.1),  # Kenya
    (4.881, 54.5),  # Nigeria
    (5.194, 64.1),  # South Africa
    (4.657, 67.6),  # Pakistan
    (4.282, 74.7),  # Bangladesh
    (5.568, 71.0),  # Indonesia
    (6.048, 69.8),  # Philippines
)

exam_scores_studied = (
    (1.0,  22),  # Student 1
    (1.2,  25),  # Student 2
    (1.4,  27),  # Student 3
    (1.5,  29),  # Student 4
    (1.7,  31),  # Student 5
    (1.8,  34),  # Student 6
    (2.0,  35),  # Student 7
    (2.2,  38),  # Student 8
    (2.3,  39),  # Student 9
    (2.5,  42),  # Student 10
    (2.6,  43),  # Student 11
    (2.8,  46),  # Student 12
    (3.0,  47),  # Student 13
    (3.1,  49),  # Student 14
    (3.3,  52),  # Student 15
    (3.5,  54),  # Student 16
    (3.6,  55),  # Student 17
    (3.8,  58),  # Student 18
    (4.0,  59),  # Student 19
    (4.1,  61),  # Student 20
    (4.3,  64),  # Student 21
    (4.5,  65),  # Student 22
    (4.6,  67),  # Student 23
    (4.8,  70),  # Student 24
    (5.0,  71),  # Student 25
    (5.1,  73),  # Student 26
    (5.3,  75),  # Student 27
    (5.5,  77),  # Student 28
    (5.6,  78),  # Student 29
    (5.8,  81),  # Student 30
    (6.0,  82),  # Student 31
    (6.2,  84),  # Student 32
    (6.3,  85),  # Student 33
    (6.5,  87),  # Student 34
    (6.7,  89),  # Student 35
    (6.8,  90),  # Student 36
    (7.0,  92),  # Student 37
    (7.3,  94),  # Student 38
    (7.6,  96),  # Student 39
    (8.0,  99),  # Student 40
)

andgate = (
    (0, 0, 0),
    (0, 1, 0),
    (1, 0, 0),
    (1, 1, 1),
)
orgate = [
    (0, 0, 0),
    (0, 1, 1),
    (1, 0, 1),
    (1, 1, 1)
]
sigmoidclass = (
    (0.0, 0.0, 0),
    (0.1, 0.2, 0),
    (0.2, 0.1, 0),
    (0.3, 0.3, 0),
    (0.0, 0.5, 0),
    (0.5, 0.0, 0),
    (0.7, 0.7, 1),
    (0.8, 0.6, 1),
    (0.6, 0.9, 1),
    (0.9, 0.9, 1),
    (0.5, 0.9, 1),
    (0.9, 0.5, 1),
)

XOR = (
    (0,0,0),
    (0,1,	1),
    (1,0,1),
    (1,1,0)
)

