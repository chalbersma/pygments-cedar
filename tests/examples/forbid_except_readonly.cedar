forbid (
  principal == User::"alice",
  action,
  resource
)
unless {
  action in Action::"readOnly"
};
