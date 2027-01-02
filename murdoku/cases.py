"""Every case, in the order they are played: the warm-up first."""

from murdoku import (
    false_coffee,
    horizontal_host,
    lifeless_cat,
    petrified_tomcat,
    silent_spritz,
    vanished_sausage,
)

CASES = (
    vanished_sausage.CASE,
    lifeless_cat.CASE,
    petrified_tomcat.CASE,
    horizontal_host.CASE,
    silent_spritz.CASE,
    false_coffee.CASE,
)
