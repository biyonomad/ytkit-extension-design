# Extension and local helper

A user action in a browser extension collects a page descriptor. An extension background component can send a small message through native messaging to a separately installed local helper. The message and response here use a fictional origin and a proposed minimal contract.

A real implementation needs a version and operation allowlist, bounded message lengths, platform permission review, a visible opt-in action, and typed success or error responses. Pass explicit parameters to any local operation. Keep paths, cookies, session material, and browser history outside the message shape.

An installed helper would need separate verification of registration, extension origin allowlisting and uninstall behavior.
