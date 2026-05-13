permit(
  principal == User::"alice",
  action in Photoflash::Role::"admin",
  resource in Album::"alice_vacation"
);
