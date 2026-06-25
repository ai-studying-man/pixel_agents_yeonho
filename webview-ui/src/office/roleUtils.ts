import type { Character, ToolActivity } from './types.js';

export const COMMAND_CENTER_TITLE = 'AI 교육 운영 프로젝트 본부';

export interface CommandRole {
  readonly key: 'supervisor' | 'content' | 'operation' | 'support';
  readonly name: string;
  readonly rank: string;
  readonly assignment: string;
  readonly badge: string;
  readonly shortStatus: string;
  readonly toneClass: string;
}

const SUPERVISOR_ROLE: CommandRole = {
  key: 'supervisor',
  name: '정 대령',
  rank: '대령',
  assignment: 'Supervisor',
  badge: '★★★★★',
  shortStatus: '전체 지휘',
  toneClass: 'role-supervisor',
};

const CONTENT_ROLE: CommandRole = {
  key: 'content',
  name: '김 소령',
  rank: '소령',
  assignment: 'Content Agent',
  badge: '★★★',
  shortStatus: '콘텐츠',
  toneClass: 'role-content',
};

const OPERATION_ROLE: CommandRole = {
  key: 'operation',
  name: '정 대위',
  rank: '대위',
  assignment: 'Operation Agent',
  badge: '★★',
  shortStatus: '운영관리',
  toneClass: 'role-operation',
};

const SUPPORT_ROLE: CommandRole = {
  key: 'support',
  name: '참모',
  rank: '참모',
  assignment: 'Support Agent',
  badge: '★',
  shortStatus: '지원',
  toneClass: 'role-support',
};

const FALLBACK_ROLES = [SUPERVISOR_ROLE, CONTENT_ROLE, OPERATION_ROLE] as const;

export function getCommandRole(
  agentId: number,
  orderedAgents: readonly number[],
  ch?: Character,
): CommandRole {
  if (ch?.isTeamLead) return SUPERVISOR_ROLE;

  const normalizedName = ch?.agentName?.toLowerCase() ?? '';
  if (
    normalizedName.includes('content') ||
    normalizedName.includes('김') ||
    normalizedName.includes('소령')
  ) {
    return CONTENT_ROLE;
  }
  if (
    normalizedName.includes('operation') ||
    normalizedName.includes('ops') ||
    normalizedName.includes('정 대위') ||
    normalizedName.includes('대위')
  ) {
    return OPERATION_ROLE;
  }

  if (ch?.leadAgentId !== undefined) {
    const siblingIds = orderedAgents.filter((id) => id !== ch.leadAgentId);
    const teammateIndex = siblingIds.indexOf(agentId);
    if (teammateIndex === 0) return CONTENT_ROLE;
    if (teammateIndex === 1) return OPERATION_ROLE;
  }

  const index = orderedAgents.indexOf(agentId);
  return FALLBACK_ROLES[index] ?? SUPPORT_ROLE;
}

export function getCommandRolePaletteIndex(
  agentId: number,
  orderedAgents: readonly number[],
  ch?: Character,
): number {
  const role = getCommandRole(agentId, orderedAgents, ch);
  if (role.key === 'supervisor') return 0;
  if (role.key === 'content') return 1;
  if (role.key === 'operation') return 2;
  return 0;
}

export function getKoreanActivityText(
  ch: Character | undefined,
  tools: readonly ToolActivity[] | undefined,
): string {
  if (!ch) return '대기 중입니다.';
  if (ch.bubbleType === 'permission') return '승인이 필요합니다.';
  if (ch.bubbleType === 'waiting' && ch.waitingAwaitingInput) return '승인을 기다리고 있습니다.';
  if (ch.bubbleType === 'waiting') return '대기 중입니다.';

  const activeTool = tools?.find((tool) => !tool.done);
  const status = activeTool?.status.toLowerCase() ?? ch.currentTool?.toLowerCase() ?? '';
  if (status.includes('read') || status.includes('grep') || status.includes('search')) {
    return '자료를 검토하고 있습니다.';
  }
  if (status.includes('edit') || status.includes('write') || status.includes('bash')) {
    return '업무를 수행하고 있습니다.';
  }
  if (status.includes('task') || status.includes('agent')) {
    return '참모에게 임무를 지시했습니다.';
  }
  if (ch.isActive) return '작전을 진행하고 있습니다.';
  return '대기 중입니다.';
}
