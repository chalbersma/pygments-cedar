permit(
  principal,
  action == Action::"view",
  resource
)
when {
  principal.department == resource.owner.department
};
