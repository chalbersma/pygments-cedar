permit(
  principal,
  action,
  resource
)
when {
  principal == resource.owner ||
  resource.admins.contains(principal)
};
