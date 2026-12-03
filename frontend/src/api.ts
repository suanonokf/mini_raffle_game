export type PlayResult= {result:'won';prize:string} |{result:'lost'} |{result:'already'}

export async function play(
  campaignId: number,
  name: string,
  phone: string
): Promise<PlayResult> {
  const response = await fetch(`/campaigns/${campaignId}/play`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, phone }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.error ?? "Something went wrong");
  }
  return data;
}