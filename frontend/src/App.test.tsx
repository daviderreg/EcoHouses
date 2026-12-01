import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { App } from "./App";

describe("App", () => {
  it("mostra il titolo della piattaforma EcoHouses", () => {
    render(<App />);
    const heading = screen.getByRole("heading", { name: /EcoHouses/i });
    expect(heading).toBeTruthy();
  });
});
