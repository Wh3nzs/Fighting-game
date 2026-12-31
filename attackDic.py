#attacks dictonary


ATTACKS = {
    "jab": {
        "duration": 75,
        "endLag": 250,
        "width": 50,
        "height": 40,
        "offsetX": 0,   # Distance from player edge
        "offsetY": 10,  # Distance from player top
        "damage": 5,
        "playerForceX": 2,
        "playerForceY": 0,
        "knockbackX": 3,
        "knockbackY": 0,
        "stun": 100
    },
    "airJab": {
        "duration": 75,
        "endLag": 300,
        "width": 50,
        "height": 40,
        "offsetX": 0,
        "offsetY": 10,
        "damage": 5,
        "playerForceX": 2,
        "playerForceY": -1,
        "knockbackX": 3,
        "knockbackY": 1,
        "stun": 130
    },
    "downSlam":{
        "duration": 100,
        "endLag": 400,
        "width": 50,
        "height": 60,
        "offsetX": -45,
        "offsetY": 60,
        "damage": 10,
        "playerForceX": 0,
        "playerForceY": 2,
        "knockbackX": 4,
        "knockbackY": -6,
        "stun": 350
    },
    "uppercut": {
        "duration": 100,
        "endLag": 400,
        "width": 50,
        "height": 60,
        "offsetX": 0,
        "offsetY": 20,
        "damage": 10,
        "playerForceX": 0,
        "playerForceY": 2,
        "knockbackX": 4,
        "knockbackY": 6,
        "stun": 350
    },
    "kick": {
        "duration": 100,
        "endLag": 400,
        "width": 60,
        "height": 50,
        "offsetX": 0,
        "offsetY": 50,
        "damage": 8,
        "playerForceX": 1,
        "playerForceY": 0,
        "knockbackX": 6,
        "knockbackY": 4,
        "stun": 150
    },
    "airKick": {
        "duration": 100,
        "endLag": 400,
        "width": 60,
        "height": 70,
        "offsetX": 0,
        "offsetY": 75,
        "damage": 8,
        "playerForceX": 1,
        "playerForceY": 0,
        "knockbackX": 6,
        "knockbackY": -2,
        "stun": 150
    }
}
