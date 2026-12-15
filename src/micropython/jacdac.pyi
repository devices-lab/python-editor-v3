"""Use Jacdac modules connected to pin 12 (V2 only).
"""

from typing import Callable, Optional

CONNECTED: int
"""Event code for a module binding to a role."""

DISCONNECTED: int
"""Event code for a role's module going away."""

class Role:
    """A client for one Jacdac module, matched by its service class.

    Example: ``button = jacdac.Role("button", 0x1473a263)``

    The first role claims pin 12 and starts Jacdac. Modules bind about a
    second later. Using a name again returns the existing role.

    :param name: A unique name for the role.
    :param service_class: The service class of the module to bind to.
    """

    def __init__(self, name: str, service_class: int) -> None: ...
    def is_connected(self) -> bool:
        """Check whether a module is bound to the role.

        Example: ``button.is_connected()``

        :return: ``True`` if a module is bound.
        """
        ...
    def read(self, reg: int, refresh_ms: int = 1000) -> Optional[bytes]:
        """Read a register.

        Example: ``thermometer.read(0x101)``

        Returns the last value received, asking for a new one once it is older
        than ``refresh_ms``. Waits up to a second for the first value.

        :param reg: The register code, such as ``0x101`` for a sensor's reading.
        :param refresh_ms: How old the value may be before asking again.
        :return: The register's bytes, or ``None`` if there is no value.
        """
        ...
    def write(self, reg: int, data: bytes) -> bool:
        """Set a register.

        Example: ``led.write(0x1, b"\\x80")``

        :param reg: The register code.
        :param data: The value's bytes.
        :return: ``True`` if it was sent.
        """
        ...
    def command(self, cmd: int, data: Optional[bytes] = None) -> bool:
        """Send a command.

        Example: ``buzzer.command(0x80, data)``

        :param cmd: The command code.
        :param data: The command's bytes.
        :return: ``True`` if it was sent.
        """
        ...
    def on(self, event: int, handler: Optional[Callable[[int], None]]) -> None:
        """Call a function when the module sends an event.

        Example: ``button.on(1, lambda event: display.show(Image.HAPPY))``

        :param event: The event code, or ``jacdac.CONNECTED`` or ``jacdac.DISCONNECTED``.
        :param handler: A function taking the event code, or ``None`` to stop.
        """
        ...
