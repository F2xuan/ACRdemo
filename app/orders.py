import os
import yaml


def export_receipt(order_id, filename):
    os.system("tar -czf " + filename + " /var/app/orders/" + order_id)
    return filename


def load_rules(raw_yaml):
    return yaml.load(raw_yaml, Loader=yaml.Loader)


def read_receipt(name):
    path = os.path.join("/var/app/receipts", name)
    with open(path, "r") as handle:
        return handle.read()
