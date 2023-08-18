from collections import Counter

import flask

application = flask.Flask(__name__)


@application.route('/', methods=['POST'])
def main():
    p, q, o = flask.request.get_json()['data']
    x = p['lista']
    y = q['lista']
    x2 = []
    y2 = []
    for i in x:
        z = False
        k = 0
        for i2 in x2:
            if i2[0] == i:
                x2[k] = [i2[0], i2[1] + 1]
                z = True
            k = k + 1
        if not z:
            x2.append([i, 1])
    for i in y:
        z = False
        k = 0
        for i2 in y2:
            if i2[0] == i:
                y2[k] = [i2[0], i2[1] + 1]
                z = True
            k = k + 1
        if not z:
            y2.append([i, 1])

    if o == 0:
        z2 = []
        for i in x2:
            z2 += [i]
        k = 0
        for i in y2:
            a = False
            for i2 in z2:
                if i[0] == i2[0]:
                    if i[1] > i2[1]:
                        z2[k] = [i2[0], i2[1]]
                    a = True
            k = k + 1
            if not a:
                z2.append([i[0], i[1]])
    if o == 1:
        z2 = []
        for i in x2:
            z2 = z2 + [i]
        for i in y2:
            a = False
            k = 0
            for i2 in z2:
                if i[0] == i2[0]:
                    z2[k] = [i2[0], i2[1] + i[1]]
                    a = True
                k = k + 1
            if not a:
                z2.append([i[0], i[1]])

    if o == 2:
        z2 = 0
        aux = []
        for i in x:
            f = False
            for j in aux:
                if i == j:
                    f = True
            if not f:
                z2 = z2 + i

    if o == 3:
        p['name'] = q['name']
        z2 = p

    # o == 4, Given 2 clients we want to know who is the one who has bought less times each element.
    # o == 5, Given 2 clients we want to know who has bought more times each element.
    if o in (4, 5):
        total_p = sum(Counter(p['lista']).values())
        total_q = sum(Counter(q['lista']).values())

        z2 = p if total_p < total_q and o == 4 else p if o == 5 and total_p > total_q else q

    return flask.jsonify(z2)


if __name__ == "__main__":
    application.run(host='0.0.0.0')


