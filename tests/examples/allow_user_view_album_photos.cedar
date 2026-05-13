permit(
  principal == User::"alice",
  action == Action::"view",
  resource in Album::"alice_vacation"
);
