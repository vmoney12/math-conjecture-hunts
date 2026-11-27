import FormalConjecturesForMathlib.Combinatorics.SimpleGraph.VertexDistance
import FormalConjecturesForMathlib.Combinatorics.SimpleGraph.Independence

/-!
# A proof of WOWII (Graffiti.pc) Conjecture 96

For a connected graph `G` on at least two vertices,
`α(G) ≤ 1 + (min_v distEven v) * (max_v l(v) - 1)`.

Proof idea (charging): fix `v` minimizing `distEven`, a maximum independent set `I`.
Send each `x ∈ I` at even distance from `v` to itself, and each `x ∈ I` at odd distance
to a neighbour one step closer to `v` (which is at even distance). Every fiber over a
vertex `e ≠ v` at even distance has at most `maxL - 1` elements, and the fiber over `v`
has at most `maxL` elements.
-/

open SimpleGraph Finset

namespace Conj96

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- A vertex at distance `d + 1` from `v` has a neighbour at distance `d` from `v`. -/
lemma exists_pred {G : SimpleGraph α} (hG : G.Connected) {v w : α} {d : ℕ}
    (h : G.dist v w = d + 1) : ∃ u, G.Adj u w ∧ G.dist v u = d := by
  obtain ⟨p, hp⟩ := hG.exists_walk_length_eq_dist w v
  rw [dist_comm, h] at hp
  cases p with
  | nil => simp at hp
  | @cons _ u _ hadj q =>
    refine ⟨u, hadj.symm, ?_⟩
    have h1 : G.dist u v ≤ q.length := dist_le q
    rw [Walk.length_cons] at hp
    have h2 : G.dist v w ≤ G.dist v u + G.dist u w := hG.dist_triangle
    have h3 : G.dist u w = 1 := dist_eq_one_iff_adj.mpr hadj.symm
    rw [dist_comm] at h1
    omega

/-- Adjacent vertices have distances to `v` differing by at most one. -/
lemma dist_le_of_adj {G : SimpleGraph α} {v a b : α} (hab : G.Adj a b) :
    G.dist v b ≤ G.dist v a + 1 ∧ G.dist v a ≤ G.dist v b + 1 := by
  rcases hab.diff_dist_adj (u := v) with h | h | h <;> omega

/-- An independent set inside the neighbourhood of `w` has at most `l(w)` elements. -/
lemma card_le_indepNeighborsCard (G : SimpleGraph α) (w : α) (S : Finset α)
    (hS : ∀ x ∈ S, G.Adj w x) (hind : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → ¬ G.Adj x y) :
    S.card ≤ indepNeighborsCard G w := by
  classical
  unfold indepNeighborsCard
  have hT : (S.subtype (fun x => x ∈ G.neighborSet w)).card = S.card := by
    rw [Finset.card_subtype]
    congr 1
    exact Finset.filter_true_of_mem (fun x hx => hS x hx)
  rw [← hT]
  apply SimpleGraph.IsIndepSet.card_le_indepNum
  intro a ha b hb hab
  rw [Finset.mem_coe, Finset.mem_subtype] at ha hb
  change ¬ G.Adj a.1 b.1
  exact hind a.1 ha b.1 hb (fun h => hab (Subtype.ext h))

/-- Adding a vertex `u` to an independent set `F` inside `N(w)`. -/
lemma insert_card_le (G : SimpleGraph α) (w u : α) (F : Finset α) (hu : G.Adj w u)
    (huF : u ∉ F) (hF : ∀ x ∈ F, G.Adj w x) (hFu : ∀ x ∈ F, ¬ G.Adj u x)
    (hind : ∀ x ∈ F, ∀ y ∈ F, x ≠ y → ¬ G.Adj x y) :
    F.card + 1 ≤ indepNeighborsCard G w := by
  have := card_le_indepNeighborsCard G w (insert u F) ?_ ?_
  · rwa [Finset.card_insert_of_notMem huF] at this
  · intro x hx
    rw [Finset.mem_insert] at hx
    rcases hx with hx | hx
    · rw [hx]; exact hu
    · exact hF x hx
  · intro x hx y hy hxy
    rw [Finset.mem_insert] at hx hy
    rcases hx with hx | hx <;> rcases hy with hy | hy
    · exact absurd (hx.trans hy.symm) hxy
    · rw [hx]; exact hFu y hy
    · rw [hy]; exact fun ha => hFu x hx ha.symm
    · exact hind x hx y hy hxy

/-- Two non-adjacent distinct neighbours of `w` force `l(w) ≥ 2`. -/
lemma two_le_of_pair (G : SimpleGraph α) (w a b : α) (ha : G.Adj w a) (hb : G.Adj w b)
    (hab : a ≠ b) (hnadj : ¬ G.Adj a b) : 2 ≤ indepNeighborsCard G w := by
  have := insert_card_le G w a {b} ha (by simpa using hab) (by simpa using hb)
    (by simpa using hnadj) (by simp)
  simpa using this

theorem conjecture96 [Nontrivial α] (G : SimpleGraph α) (h : G.Connected) :
    let minDistEven := (Finset.univ.image (distEven G)).min' (by simp)
    let maxL := (Finset.univ.image (fun v => indepNeighborsCard G v)).max' (by simp)
    (G.indepNum : ℝ) ≤ 1 + (minDistEven : ℝ) * ((maxL : ℝ) - 1) := by
  intro minDistEven maxL
  obtain ⟨v, -, hv⟩ : ∃ v ∈ (Finset.univ : Finset α), distEven G v = minDistEven :=
    Finset.mem_image.mp (Finset.min'_mem _ _)
  have hm : ∀ w, indepNeighborsCard G w ≤ maxL := fun w =>
    Finset.le_max' _ _ (Finset.mem_image_of_mem _ (Finset.mem_univ w))
  set m := maxL with hmdef
  -- a maximum independent set
  obtain ⟨I, hI⟩ := G.exists_isNIndepSet_indepNum
  have hIind : ∀ x ∈ I, ∀ y ∈ I, x ≠ y → ¬ G.Adj x y := fun x hx y hy hxy =>
    hI.isIndepSet (Finset.mem_coe.mpr hx) (Finset.mem_coe.mpr hy) hxy
  -- m ≥ 1 : v has a neighbour
  have hm1 : 1 ≤ m := by
    obtain ⟨w, hw⟩ := exists_ne v
    obtain ⟨p, -⟩ := h.exists_walk_length_eq_dist v w
    cases p with
    | nil => exact absurd rfl hw.symm
    | @cons _ y _ hadj q =>
      have := card_le_indepNeighborsCard G v {y} (by simpa using hadj) (by simp)
      simpa using this.trans (hm v)
  -- choice of target for each vertex
  have key : ∀ x, ∃ y, Even (G.dist v y) ∧
      ((Even (G.dist v x) ∧ y = x) ∨
        (¬ Even (G.dist v x) ∧ G.Adj x y ∧ G.dist v x = G.dist v y + 1)) := by
    intro x
    by_cases hx : Even (G.dist v x)
    · exact ⟨x, hx, Or.inl ⟨hx, rfl⟩⟩
    · have hpos : G.dist v x ≠ 0 := by rintro h0; rw [h0] at hx; exact hx ⟨0, rfl⟩
      obtain ⟨u, hu, hdu⟩ := exists_pred h (v := v) (w := x) (d := G.dist v x - 1) (by omega)
      refine ⟨u, ?_, Or.inr ⟨hx, hu.symm, by omega⟩⟩
      have : G.dist v x = G.dist v u + 1 := by omega
      rw [this, Nat.even_add_one] at hx
      exact not_not.mp hx
  choose f hf using key
  set E : Finset α := Finset.univ.filter (fun w => Even (G.dist v w)) with hEdef
  have hEcard : E.card = distEven G v := rfl
  have hvE : v ∈ E := by simp [hEdef]
  have hmaps : (I : Set α).MapsTo f E := fun x _ => by simp [hEdef, (hf x).1]
  have hsum := Finset.card_eq_sum_card_fiberwise hmaps
  -- fibers over vertices of I are at most singletons
  have fiber_in : ∀ e ∈ I, (I.filter (fun a => f a = e)).card ≤ 1 := by
    intro e he
    apply Finset.card_le_one.mpr
    intro a ha b hb
    have key2 : ∀ x ∈ I.filter (fun a => f a = e), x = e := by
      intro x hx
      rw [Finset.mem_filter] at hx
      rcases (hf x).2 with ⟨-, hfx⟩ | ⟨-, hadj, -⟩
      · rw [← hfx, hx.2]
      · rw [hx.2] at hadj
        by_contra hne
        exact hIind x hx.1 e he hne hadj
    rw [key2 a ha, key2 b hb]
  -- fibers over vertices outside I are independent sets in the neighbourhood
  have fiber_out : ∀ e ∉ I, ∀ x ∈ I.filter (fun a => f a = e),
      G.Adj e x ∧ G.dist v x = G.dist v e + 1 := by
    intro e he x hx
    rw [Finset.mem_filter] at hx
    rcases (hf x).2 with ⟨-, hfx⟩ | ⟨-, hadj, hd⟩
    · have hex : e = x := hx.2.symm.trans hfx
      exact absurd (by rw [hex]; exact hx.1) he
    · rw [hx.2] at hadj hd
      exact ⟨hadj.symm, hd⟩
  have fiber_ind : ∀ e, ∀ x ∈ I.filter (fun a => f a = e), ∀ y ∈ I.filter (fun a => f a = e),
      x ≠ y → ¬ G.Adj x y := fun e x hx y hy =>
    hIind x (Finset.mem_filter.mp hx).1 y (Finset.mem_filter.mp hy).1
  have fiber_v : (I.filter (fun a => f a = v)).card ≤ m := by
    by_cases hvI : v ∈ I
    · exact (fiber_in v hvI).trans hm1
    · exact (card_le_indepNeighborsCard G v _ (fun x hx => (fiber_out v hvI x hx).1)
        (fiber_ind v)).trans (hm v)
  have fiber_e : ∀ e ∈ E.erase v, (I.filter (fun a => f a = e)).card ≤ m - 1 := by
    intro e heE
    rw [Finset.mem_erase] at heE
    have hev : Even (G.dist v e) := by simpa [hEdef] using heE.2
    have hpos : G.dist v e ≠ 0 := (h.pos_dist_of_ne (Ne.symm heE.1)).ne'
    have h2 : 2 ≤ G.dist v e := by
      rcases hev with ⟨k, hk⟩; omega
    obtain ⟨u, hue, hdu⟩ := exists_pred h (v := v) (w := e) (d := G.dist v e - 1) (by omega)
    by_cases heI : e ∈ I
    · -- here m ≥ 2, witnessed by the neighbourhood of `u`
      obtain ⟨u', hu'u, hdu'⟩ := exists_pred h (d := G.dist v e - 2) (v := v) (w := u)
        (by omega)
      have hne : u' ≠ e := by rintro rfl; omega
      have hnadj : ¬ G.Adj u' e := by
        intro ha; have := dist_le_of_adj (v := v) ha; omega
      have h2le := two_le_of_pair G u u' e hu'u.symm hue hne hnadj
      have := (fiber_in e heI)
      have := hm u
      omega
    · -- the fiber together with `u` is independent in the neighbourhood of `e`
      set F := I.filter (fun a => f a = e) with hF
      have huF : u ∉ F := by
        intro huF; have := (fiber_out e heI u huF).2; omega
      have nadj_u : ∀ z ∈ F, ¬ G.Adj u z := by
        intro z hz ha
        have := (fiber_out e heI z hz).2
        have := dist_le_of_adj (v := v) ha
        omega
      have hbound := insert_card_le G e u F hue.symm huF (fun x hx => (fiber_out e heI x hx).1)
        nadj_u (fiber_ind e)
      have := hm e
      omega
  -- sum up
  have hcard : I.card ≤ m + (E.erase v).card * (m - 1) := by
    rw [hsum, ← Finset.add_sum_erase _ _ hvE]
    have : ∑ e ∈ E.erase v, (I.filter (fun a => f a = e)).card ≤
        ∑ _e ∈ E.erase v, (m - 1) := Finset.sum_le_sum fiber_e
    rw [Finset.sum_const, smul_eq_mul] at this
    exact Nat.add_le_add fiber_v this
  rw [Finset.card_erase_of_mem hvE, hEcard, hv] at hcard
  have hmin1 : 1 ≤ minDistEven := by
    rw [← hv, ← hEcard]; exact Finset.card_pos.mpr ⟨v, hvE⟩
  have hIcard : (G.indepNum : ℝ) = I.card := by rw [hI.card_eq]
  rw [hIcard]
  have hc : ((I.card : ℕ) : ℝ) ≤ ((m + (minDistEven - 1) * (m - 1) : ℕ) : ℝ) := by
    exact_mod_cast hcard
  push_cast [Nat.cast_sub hm1, Nat.cast_sub hmin1] at hc
  nlinarith [hc]

end Conj96

